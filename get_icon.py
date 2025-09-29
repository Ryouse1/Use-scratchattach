#!/usr/bin/env python3
import sys
import requests

def get_user_icon_url(username: str):
    """Scratch APIからユーザーのアイコンURLを取得"""
    url = f"https://api.scratch.mit.edu/users/{username}"
    resp = requests.get(url)
    if resp.status_code == 200:
        data = resp.json()
        # 90x90サイズのアイコンURL
        return data["profile"]["images"]["90x90"]
    return None

def main():
    if len(sys.argv) < 2:
        print("使い方: python3 get_icon.py <Scratchユーザー名>")
        sys.exit(1)

    username = sys.argv[1]
    icon_url = get_user_icon_url(username)

    if icon_url:
        print(f"ユーザー: {username}")
        print(f"アイコンURL: {icon_url}")
    else:
        print("ユーザーが見つかりませんでした")

if __name__ == "__main__":
    main()
