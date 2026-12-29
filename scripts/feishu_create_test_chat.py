"""Create a private Feishu test chat and print its chat_id for GitHub Secrets setup."""

from __future__ import annotations

import os
from datetime import datetime, timezone

import httpx

API = "https://open.feishu.cn/open-apis"
TOKEN_URL = "https://accounts.feishu.cn/oauth/v3/token"
REQUIRED_SCOPE = "im:chat"


def main() -> None:
    app_id = os.environ["FEISHU_APP_ID"].strip()
    app_secret = os.environ["FEISHU_APP_SECRET"].strip()
    if not app_id or not app_secret:
        raise SystemExit("FEISHU_APP_ID and FEISHU_APP_SECRET are required")

    with httpx.Client(timeout=30.0) as client:
        token_response = client.post(
            TOKEN_URL,
            json={
                "grant_type": "client_credentials",
                "client_id": app_id,
                "client_secret": app_secret,
                "scope": REQUIRED_SCOPE,
            },
        )
        token_data = token_response.json()
        if token_response.is_error or token_data.get("code", 0) != 0 or not token_data.get("access_token"):
            raise SystemExit(
                f"Feishu token request failed: http_status={token_response.status_code} "
                f"code={token_data.get('code', token_data.get('error'))} "
                f"msg={token_data.get('msg', token_data.get('error_description'))}"
            )

        effective_scope = str(token_data.get("scope", ""))
        print(f"Feishu credential App ID suffix: ...{app_id[-6:]}")
        print(f"Effective tenant_access_token scopes: {effective_scope or '(scope field absent)'}")
        if REQUIRED_SCOPE not in effective_scope.split():
            raise SystemExit(
                f"Token was issued without required scope {REQUIRED_SCOPE}; "
                "check app identity permission activation and test-tenant installation."
            )

        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
        response = client.post(
            f"{API}/im/v1/chats",
            headers={
                "Authorization": f"Bearer {token_data['access_token']}",
                "Content-Type": "application/json; charset=utf-8",
            },
            json={
                "name": f"Horizon PDF测试群 {timestamp}",
                "chat_mode": "group",
                "chat_type": "private",
            },
        )
        try:
            data = response.json()
        except ValueError:
            data = {"code": "non_json_response", "msg": response.text[:500]}

        if response.is_error or data.get("code") != 0 or not data.get("data", {}).get("chat_id"):
            request_id = response.headers.get("X-Request-Id", "unavailable")
            raise SystemExit(
                f"Feishu create-chat failed: http_status={response.status_code} "
                f"code={data.get('code')} msg={data.get('msg')} request_id={request_id}"
            )

        print("FEISHU_CHAT_ID=" + data["data"]["chat_id"])
        print("群聊已创建。请将上面的 chat_id 保存为 GitHub Actions Secret：FEISHU_CHAT_ID。")
        print("本流程不会输出 App Secret 或 tenant_access_token。")


if __name__ == "__main__":
    main()
