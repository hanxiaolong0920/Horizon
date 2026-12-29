"""Add the configured Feishu user to the existing Horizon PDF test chat."""

from __future__ import annotations

import os
import httpx

API = "https://open.feishu.cn/open-apis"
TOKEN_URL = "https://accounts.feishu.cn/oauth/v3/token"
REQUESTED_SCOPE = "im:chat.members:write_only"


def main() -> None:
    app_id = os.environ["FEISHU_APP_ID"].strip()
    app_secret = os.environ["FEISHU_APP_SECRET"].strip()
    chat_id = os.environ["FEISHU_CHAT_ID"].strip()
    open_id = os.environ["FEISHU_USER_OPEN_ID"].strip()
    if not all((app_id, app_secret, chat_id, open_id)):
        raise SystemExit("FEISHU_APP_ID, FEISHU_APP_SECRET, FEISHU_CHAT_ID and FEISHU_USER_OPEN_ID are required")
    if not open_id.startswith("ou_"):
        raise SystemExit("FEISHU_USER_OPEN_ID must be a Feishu Open ID beginning with 'ou_'")

    with httpx.Client(timeout=30.0) as client:
        token_response = client.post(
            TOKEN_URL,
            json={
                "grant_type": "client_credentials",
                "client_id": app_id,
                "client_secret": app_secret,
                "scope": REQUESTED_SCOPE,
            },
        )
        try:
            token_data = token_response.json()
        except ValueError:
            raise SystemExit(
                f"Feishu token response was not JSON: HTTP {token_response.status_code}; "
                f"body={token_response.text[:300]}"
            )
        if token_response.is_error or token_data.get("code", 0) != 0 or not token_data.get("access_token"):
            raise SystemExit(
                f"Feishu token request failed: HTTP {token_response.status_code}; "
                f"code={token_data.get('code', token_data.get('error'))}; "
                f"msg={token_data.get('msg', token_data.get('error_description'))}"
            )

        scopes = set(str(token_data.get("scope", "")).split())
        print(f"Requested scope: {REQUESTED_SCOPE}")
        print(f"Effective scope present: {REQUESTED_SCOPE in scopes}")
        if REQUESTED_SCOPE not in scopes:
            raise SystemExit("The issued tenant_access_token does not include im:chat.members:write_only")

        response = client.post(
            f"{API}/im/v1/chats/{chat_id}/members",
            params={"member_id_type": "open_id", "succeed_type": 0},
            headers={
                "Authorization": f"Bearer {token_data['access_token']}",
                "Content-Type": "application/json; charset=utf-8",
            },
            json={"id_list": [open_id]},
        )
        try:
            result = response.json()
        except ValueError:
            result = {"msg": response.text[:500]}
        if response.is_error or result.get("code") != 0:
            request_id = response.headers.get("X-Request-Id", "unavailable")
            raise SystemExit(
                f"Feishu add-member failed: HTTP {response.status_code}; "
                f"code={result.get('code')}; msg={result.get('msg')}; request_id={request_id}"
            )
        data = result.get("data", {})
        invalid = data.get("invalid_id_list", [])
        missing = data.get("not_existed_id_list", [])
        pending = data.get("pending_approval_id_list", [])
        if invalid or missing or pending:
            raise SystemExit(
                f"Feishu did not fully add the user: invalid={invalid}, "
                f"not_existed={missing}, pending_approval={pending}"
            )
        print("FEISHU_ADD_MEMBER=SUCCESS")
        print("已将配置的 Open ID 加入 Horizon PDF 测试群。")
        print("请打开飞书客户端刷新群聊列表；本脚本不会输出 App Secret 或 access token。")


if __name__ == "__main__":
    main()
