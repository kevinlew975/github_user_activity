import sys
import requests
# cli interface

# run from command line
# accept user as argument
# fetch user recent actvity using GitHub API
# display it in terminal


if len(sys.argv) == 2:
    cli_user = sys.argv[1]

# https://api.github.com/users/kevinlew975/events
url = 'https://api.github.com/users/kevinlew975/events'
response = requests.get(url)
print(type(response))
