"""Create a private Feishu test chat and print its chat_id for GitHub Secrets setup."""

from __future__ import annotations

import os
from datetime import datetime, timezone

import httpx

API = "https://open.feishu.cn/open-apis"


def main() -> None:
    app_id = os.environ["FEISHU_APP_ID"].strip()
    app_secret = os.environ["FEISHU_APP_SECRET"].strip()
    if not app_id or not app_secret:
        raise SystemExit("FEISHU_APP_ID and FEISHU_APP_SECRET are required")

    with httpx.Client(timeout=30.0) as client:
        token_response = client.post(
            f"{API}/auth/v3/tenant_access_token/internal",
            json={"app_id": app_id, "app_secret": app_secret},
        )
        token_response.raise_for_status()
        token_data = token_response.json()
        if token_data.get("code") != 0 or not token_data.get("tenant_access_token"):
            raise SystemExit(
                f"Feishu token request failed: code={token_data.get('code')} "
                f"msg={token_data.get('msg')}"
            )

        effective_scope = token_data.get("scope", "")
        if isinstance(effective_scope, list):
            scope_text = " ".join(str(x) for x in effective_scope)
        else:
            scope_text = str(effective_scope)
        print(f"Feishu credential App ID suffix: ...{app_id[-6:]}")
        print(f"Effective tenant_access_token scopes: {scope_text or '(scope field absent)'}")

        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
        response = client.post(
            f"{API}/im/v1/chats",
            headers={
                "Authorization": f"Bearer {token_data['tenant_access_token']}",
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
            raise SystemExit(
                f"Feishu create-chat failed: http_status={response.status_code} "
                f"code={data.get('code')} msg={data.get('msg')}"
            )

        print("FEISHU_CHAT_ID=" + data["data"]["chat_id"])
        print("群聊已创建。请将上面的 chat_id 保存为 GitHub Actions Secret：FEISHU_CHAT_ID。")
        print("本流程不会输出 App Secret 或 tenant_access_token。")


if __name__ == "__main__":
    main()
