#!/usr/bin/env python3
import sys
import requests
import pandas as pd
from tabulate import tabulate


# fetch user recent actvity using GitHub API
# https://api.github.com/users/kevinlew975/events
def send_req(user):
    url = f'https://api.github.com/users/{user}/events'
    try: 
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return response.json()
    except requests.exceptions.HTTPError as err:
        print(f'HTTP error occured {err}')
    except requests.exceptions.RequestException as err:
        print(f'Network or connection error {err}')

# convert response to df and filter for relevant columns
def make_df(events):
    df = pd.json_normalize(events)
    return df[['type', 'created_at', 'repo.name', 'payload.ref']]

# display it in terminal
def disp_term(df):
    print(df.to_markdown(index=False))

def main():
    # accept user as argument
    if len(sys.argv) == 2:
        cli_user = sys.argv[1]

    events = send_req(cli_user)
    df = make_df(events)
    disp_term(df)

if __name__ == "__main__":
    main()