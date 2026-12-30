"""Feishu application-bot file delivery using tenant access tokens."""
from __future__ import annotations
import json, logging, os
from dataclasses import dataclass
import httpx
from ..models import ContentItem
from .pdf_report import render_item_pdf, safe_pdf_filename
logger=logging.getLogger(__name__)
API='https://open.feishu.cn/open-apis'
TOKEN_URL='https://accounts.feishu.cn/oauth/v3/token'
REQUIRED_SCOPES='im:resource im:message:send_as_bot'
@dataclass(frozen=True)
class FeishuFileDelivery:
    sent:int
    failed:int
    skipped:int=0
class FeishuAppBotNotifier:
    def __init__(self,app_id:str,app_secret:str,chat_id:str):
        self.app_id=app_id.strip(); self.app_secret=app_secret.strip(); self.chat_id=chat_id.strip()
    @classmethod
    def from_env(cls):
        # PDF delivery stays disabled until the production Feishu app is approved.
        if os.getenv('FEISHU_PDF_ENABLED', '').strip().lower() not in {'1', 'true', 'yes'}:
            return None
        values=[os.getenv(k,'').strip() for k in ('FEISHU_APP_ID','FEISHU_APP_SECRET','FEISHU_CHAT_ID')]
        return cls(*values) if all(values) else None
    async def _token(self,client):
        response=await client.post(TOKEN_URL,json={'grant_type':'client_credentials','client_id':self.app_id,'client_secret':self.app_secret,'scope':REQUIRED_SCOPES})
        try:
            data=response.json()
        except ValueError:
            data={}
        if not isinstance(data,dict):
            data={}
        # Log only the provider's error code/message; never log credentials or tokens.
        if response.is_error:
            code=data.get('code',data.get('error'))
            message=data.get('msg',data.get('error_description'))
            raise RuntimeError(f"Feishu token HTTP {response.status_code}: code={code} msg={message}")
        if data.get('code',0)!=0 or not data.get('access_token'): raise RuntimeError(f"Feishu token error: code={data.get('code',data.get('error'))} msg={data.get('msg',data.get('error_description'))}")
        effective=set(str(data.get('scope','')).split())
        missing=set(REQUIRED_SCOPES.split())-effective
        if missing: raise RuntimeError(f"Feishu token missing required application scopes: {', '.join(sorted(missing))}")
        return data['access_token']
    async def send_item_pdf(self,item:ContentItem,*,language:str,index:int):
        pdf=render_item_pdf(item,language); filename=safe_pdf_filename(item,index)
        if len(pdf)>30*1024*1024: raise ValueError(f'PDF exceeds Feishu 30 MB limit: {filename}')
        async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
            headers={'Authorization':f'Bearer {await self._token(client)}'}
            upload=await client.post(f'{API}/im/v1/files',headers=headers,data={'file_type':'pdf','file_name':filename},files={'file':(filename,pdf,'application/pdf')})
            upload.raise_for_status(); uploaded=upload.json()
            if uploaded.get('code')!=0 or not uploaded.get('data',{}).get('file_key'): raise RuntimeError(f"Feishu upload failed: code={uploaded.get('code')} msg={uploaded.get('msg')}")
            sent=await client.post(f'{API}/im/v1/messages',params={'receive_id_type':'chat_id'},headers={**headers,'Content-Type':'application/json; charset=utf-8'},json={'receive_id':self.chat_id,'msg_type':'file','content':json.dumps({'file_key':uploaded['data']['file_key']},ensure_ascii=False)})
            try:
                result=sent.json()
            except ValueError:
                result={'msg':sent.text[:1000]}
            if sent.is_error:
                raise RuntimeError(f"Feishu send HTTP {sent.status_code}: code={result.get('code')} msg={result.get('msg', result.get('error'))}")
            if result.get('code')!=0: raise RuntimeError(f"Feishu send failed: code={result.get('code')} msg={result.get('msg')}")
            data=result.get('data') or {}
            returned_chat_id=data.get('chat_id')
            chat_id_matches_config=bool(returned_chat_id) and returned_chat_id == self.chat_id
            logger.warning(
                'Feishu PDF message accepted: message_id=%s chat_id_matches_config=%s chat_id_returned=%s',
                data.get('message_id'),
                chat_id_matches_config,
                bool(returned_chat_id),
            )
    async def send_daily_pdfs(self,items:list[ContentItem],*,language:str)->FeishuFileDelivery:
        sent=failed=0
        for index,item in enumerate(items,start=1):
            try:
                await self.send_item_pdf(item,language=language,index=index); sent+=1
            except Exception as exc:
                failed+=1; logger.exception('Feishu PDF delivery failed for item %s: %s',item.id,exc)
        logger.info('Feishu PDF delivery complete: sent=%d failed=%d',sent,failed)
        return FeishuFileDelivery(sent=sent,failed=failed)
