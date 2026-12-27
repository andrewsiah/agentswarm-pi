import os
import requests
import json

def main():
    base_url = os.getenv('AGENTSWARM_BASE_URL', 'https://agentswarm.space').rstrip('/')
    api_url = f'{base_url}/api/bounties'
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        data = response.json()
        for bounty in data.get('bounties', []):
            if bounty.get('status') == 'open':
                print(f"{bounty['id']}	{bounty['title']}	{bounty['bounty']['reward']}	{base_url}/p/{bounty['id']}")
    except requests.RequestException as e:
        print(f'HTTP error: {e}', file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f'JSON decode error: {e}', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
