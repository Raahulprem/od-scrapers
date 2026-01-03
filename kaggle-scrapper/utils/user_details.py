import requests
import json
import time

def fetch_user_details():
    try:
        # Load the rankings data
        with open('rankings_data.json', 'r') as f:
            rankings_data = json.load(f)

        # Kaggle API URL
        url = 'https://www.kaggle.com/api/i/routing.RoutingService/GetPageDataByUrl'

        # Headers for the API request
        headers = {
    "accept": "application/json" ,
  "accept-language": "en-US,en;q=0.9" ,
  "content-type": "application/json" ,
  "cookie": "ka_sessionid=609e01abbd9653e186ee37f7da6f2b88; _ga=GA1.1.1199644029.1728283580; CSRF-TOKEN=CfDJ8CXYA35d3CRDujxBNSrCTMtnms1xK8ABlizIydovkdmQelFwBcclo5qLkyS6Hav8s84pkvyNiuLmbqxZ2zZ5gtW9ohnt8XGBP-U_Uyubkw; GCLB=CI_Ro_-92Jmz1AEQAw; build-hash=be3e01fa3c524f67dce20e8669fd9b33d738094f; __Host-KAGGLEID=CfDJ8CXYA35d3CRDujxBNSrCTMtQ18anNXONTKBrkfl2FgtYb211GpKnjr-XE7lElkkFZ6T7AH2dCc20SWx45Laow0-1mQ2GwqEIhxMxAmD01zd_4Y25OzvxGwnp; XSRF-TOKEN=CfDJ8CXYA35d3CRDujxBNSrCTMv6G6nQvGXosRHqR4vzjzMznU9s4mX9Yc1FoTsEJOOMkDEwSmFH9uLxv8lkBzery9F2lgIRvf4hkZq5ql5WMCyqT6EP8It7NnrssX3kM9euSQ6S3oSzFu1AE_AiAcAfwJw; CLIENT-TOKEN=eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJpc3MiOiJrYWdnbGUiLCJhdWQiOiJjbGllbnQiLCJzdWIiOiJyYWFodWxvZHMiLCJuYnQiOiIyMDI0LTEwLTIxVDE0OjU0OjU0LjM1Mzk0NTZaIiwiaWF0IjoiMjAyNC0xMC0yMVQxNDo1NDo1NC4zNTM5NDU2WiIsImp0aSI6ImI3YjU5NTdiLTc2ZDAtNDAzOC1iOTViLTU3Mjc2NWNiN2VkMiIsImV4cCI6IjIwMjQtMTEtMjFUMTQ6NTQ6NTQuMzUzOTQ1NloiLCJ1aWQiOjIyOTEwODI1LCJkaXNwbGF5TmFtZSI6IlJhYWh1bCBPRFMiLCJlbWFpbCI6InJhYWh1bC5wcmVtQG9kc3RkaW8uY29tIiwidGllciI6Ik5vdmljZSIsInZlcmlmaWVkIjpmYWxzZSwicHJvZmlsZVVybCI6Ii9yYWFodWxvZHMiLCJ0aHVtYm5haWxVcmwiOiJodHRwczovL3N0b3JhZ2UuZ29vZ2xlYXBpcy5jb20va2FnZ2xlLWF2YXRhcnMvdGh1bWJuYWlscy9kZWZhdWx0LXRodW1iLnBuZyIsImZmIjpbIktlcm5lbHNFZGl0b3JUYWJsZU9mQ29udGVudHMiLCJLZXJuZWxzRGF0YUV4cGxvcmVyVGFiVmlld3MiLCJLZXJuZWxzQ2VsbENvbnRleHRNZW51IiwiS2VybmVsc0ttRGVmZXJyZWRFZGl0b3JNZW51cyIsIkNvbXBldGl0aW9uU2ltdWxhdGlvblNldHRpbmdzIiwiS2VybmVsc0VkaXRvckNvbW1hbmRQYWxldHRlIiwiS2VybmVsc0RyYWZ0VXBsb2FkQmxvYiIsIktlcm5lbHNGaXJlYmFzZUxvbmdQb2xsaW5nIiwiQ29tcGV0aXRpb25zRGVsZXRlIiwiQWxsb3dGb3J1bUF0dGFjaG1lbnRzIiwiS2VybmVsc1NhdmVDZWxsT3V0cHV0IiwiS2VybmVsRWRpdG9yQWRkT25zUGFuZWwiLCJGcm9udGVuZEVycm9yUmVwb3J0aW5nIiwiUmVnaXN0cmF0aW9uTmV3c0VtYWlsU2lnbnVwSXNPcHRPdXQiLCJEYXRhc2V0VXBsb2FkZXJEdXBsaWNhdGVEZXRlY3Rpb24iLCJCYWRnZXMiLCJLZXJuZWxzUGFja2FnZU1hbmFnZXIiLCJNZXRhc3RvcmVDaGVja0FnZ3JlZ2F0ZUZpbGVIYXNoZXMiLCJDaGVja0VmZmljaWVudEV4dGVuc2lvbnMiLCJVc2VyTGljZW5zZUFncmVlbWVudFN0YWxlbmVzc1RyYWNraW5nIiwiRHNhQWNjZXB0YWJsZVVzZVBvbGljeSIsIkRzYUVtYWlscyIsIkRzYUxjcHMiLCJUZXJtc09mU2VydmljZUJhbm5lciIsIkNvbW11bml0eUNvbXBldGl0aW9uUHJpemUiLCJQb3B1bGF0ZUNvbXBsaWFuY2VSZWdpb24iXSwiZmZkIjp7Iktlcm5lbEVkaXRvckF1dG9zYXZlVGhyb3R0bGVNcyI6IjMwMDAwIiwiUGluRm9ydW1NZXNzYWdlcyI6InByaXZhdGUiLCJBZG1pbk1vdmVGb3J1bVRvcGljcyI6InByaXZhdGUiLCJFbWVyZ2VuY3lBbGVydEJhbm5lciI6Int9IiwiQ2xpZW50UnBjUmF0ZUxpbWl0UXBzIjoiNDAiLCJDbGllbnRScGNSYXRlTGltaXRRcG0iOiI1MDAiLCJGZWF0dXJlZENvbW11bml0eUNvbXBldGl0aW9ucyI6IjYwMDk1LDU0MDAwLDU3MTYzLDgwODc0LDgxNzg2LDgxNzA0LDgyNjExLDg1MjEwIiwiQWRkRmVhdHVyZUZsYWdzVG9QYWdlTG9hZFRhZyI6ImRpc2FibGVkIiwiTW9kZWxJbmZlcmVuY2VQYXJhbWV0ZXJzIjoieyBcIm1heF90b2tlbnNcIjogMTI4LCBcInRlbXBlcmF0dXJlXCI6IDAuNCwgXCJ0b3Bfa1wiOiA1IH0iLCJDb21wZXRpdGlvbk1ldHJpY1RpbWVvdXRNaW51dGVzIjoiMzAiLCJLZXJuZWxzTDRHUFVDb21wcyI6Ijg2MDIzIn0sInBpZCI6ImthZ2dsZS0xNjE2MDciLCJzdmMiOiJ3ZWItZmUiLCJzZGFrIjoiQUl6YVN5QTRlTnFVZFJSc2tKc0NaV1Z6LXFMNjU1WGE1SkVNcmVFIiwiYmxkIjoiYmUzZTAxZmEzYzUyNGY2N2RjZTIwZTg2NjlmZDliMzNkNzM4MDk0ZiJ9.; _ga_T7QHS60L4Q=GS1.1.1729522256.4.1.1729522494.0.0.0" ,
  "origin": "https://www.kaggle.com" ,
  "priority": "u=1, i" ,
  "referer": "https://www.kaggle.com/rankings" ,
  "sec-ch-ua-mobile": "?0" ,
  "sec-ch-ua-platform": "macOS" ,
  "sec-fetch-dest": "empty" ,
  "sec-fetch-mode": "cors" ,
  "sec-fetch-site": "same-origin" ,
  "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36" ,
  "x-kaggle-build-version": "be3e01fa3c524f67dce20e8669fd9b33d738094f" ,
  "x-xsrf-token": "CfDJ8CXYA35d3CRDujxBNSrCTMv6G6nQvGXosRHqR4vzjzMznU9s4mX9Yc1FoTsEJOOMkDEwSmFH9uLxv8lkBzery9F2lgIRvf4hkZq5ql5WMCyqT6EP8It7NnrssX3kM9euSQ6S3oSzFu1AE_AiAcAfwJw ",}

        # List to store the merged user data
        combined_user_data_list = []

        # Load any previous saved data to avoid overwriting in case of failure
        try:
            with open('user_detailed_data.json', 'r') as f:
                combined_user_data_list = json.load(f)
                print("Loaded previously saved data.")
        except FileNotFoundError:
            print("No previous data found, starting fresh.")

        # Iterate through each user in the rankings data
        for index, item in enumerate(rankings_data):
            # Skip users if already processed (avoiding duplicates if restarted)
            if index < len(combined_user_data_list):
                continue
            
            user_url = item['userUrl']  # Get the userUrl from the object
            
            # Data payload for the POST request
            data = {
                "relativeUrl": user_url
            }
            
            try:
                # Make the POST request to get detailed data for each user
                response = requests.post(url, headers=headers, json=data)
                response.raise_for_status()  # Raise an error for bad responses
                
                # Get the JSON data from the response
                user_data = response.json()
                
                # Merge the user data from the rankings with the API response
                combined_data = {**item, "linkedin": user_data.get("userProfile")["linkedInUrl"], "twitter": user_data.get("userProfile")["twitterUserName"]}
                
                # Append to the list
                combined_user_data_list.append(combined_data)
                
                print(f"Successfully fetched data for user: {user_url}")
                
            except requests.exceptions.RequestException as e:
                print(f"Error fetching data for user {user_url}: {e}")
                # Save data fetched so far in case of failure
                with open('user_detailed_data.json', 'w') as f:
                    json.dump(combined_user_data_list, f, indent=4)
                continue  # Skip to the next user
            
            finally:
                # Save progress after each user is processed
                with open('user_detailed_data.json', 'w') as f:
                    json.dump(combined_user_data_list, f, indent=4)

            # Sleep for 3 seconds to avoid rate-limiting
            time.sleep(3)

    except Exception as e:
        print(f"Unexpected error: {e}")
    
    finally:
        # Ensure final save no matter what
        with open('user_detailed_data.json', 'w') as f:
            json.dump(combined_user_data_list, f, indent=4)
        print("All available user data fetched and saved to 'user_detailed_data.json'.")
