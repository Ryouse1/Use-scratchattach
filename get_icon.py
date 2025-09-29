#!/usr/bin/env python3
import requests

PROJECT_ID = "1222519231"
CLOUD_URL = f"https://clouddata.scratch.mit.edu/logs?projectid={PROJECT_ID}&limit=1&offset=0"

def get_latest_selected_user():
    """
    クラウド変数☁ selected_userの最新値を取得する
    """
    logs = requests.get(CLOUD_URL).json()
    for entry in logs:
        if entry["name"].strip() == "☁ selected_user":
            return entry["value"]
    return None

def get_user_icon_url(username: str):
    """
    Scratch APIからユーザーのアイコンURLを取得する
    """
    url = f"https://api.scratch.mit.edu/users/{username}"
    resp = requests.get(url)
    if resp.status_code == 200:
        data = resp.json()
        return data["profile"]["images"]["90x90"]  # 90x90サイズのアイコン
    return None

def main():
    username = get_latest_selected_user()
    if username:
        print(f"Scratchユーザー名: {username}")
        icon_url = get_user_icon_url(username)
        if icon_url:
            print(f"アイコンURL: {icon_url}")
        else:
            print("ユーザーのアイコンが取得できませんでした")
    else:
        print("クラウド変数 '☁ selected_user' の値が見つかりませんでした")

if __name__ == "__main__":
    main()
