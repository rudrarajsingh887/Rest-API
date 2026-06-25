#!/bin/python3

import math
import os
import random
import re
import sys
import requests as re



#
# Complete the 'getTotalGoals' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. STRING team
#  2. INTEGER year
#

def getTotalGoals(team, year):
    # Write your code here
    total_goals=0
    page=1
    while True:
        url=f"https://jsonmock.hackerrank.com/api/football_matches?year={year}&team1={team}&page={page}"
        response=re.get(url).json()
        for match  in response['data']:
            total_goals+=int(match['team1goals'])
        if page>=response['total_pages']:
            break
        page+=1
    page=1
    while True:
        url=f"https://jsonmock.hackerrank.com/api/football_matches?year={year}&team2={team}&page={page}"
        response=re.get(url).json()
        for match  in response['data']:
            total_goals+=int(match['team2goals'])
        if page>=response['total_pages']:
            break
        page+=1
    return total_goals
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    team = input()

    year = int(input().strip())

    result = getTotalGoals(team, year)

    fptr.write(str(result) + '\n')

    fptr.close()
