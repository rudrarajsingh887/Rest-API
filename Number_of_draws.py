#!/bin/python3

import math
import os
import random
import re
import sys
import  requests as re


#
# Complete the 'getNumDraws' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER year as parameter.
#

def getNumDraws(year):
    # Write your code here
    draws=0
    for goals in range(11):
        url=f"https://jsonmock.hackerrank.com/api/football_matches?year={year}&team1goals={goals}&teams2goals={goals}"
        response=re.get(url).json()
        draws+=response['total']
    return draws
        

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    year = int(input().strip())

    result = getNumDraws(year)

    fptr.write(str(result) + '\n')

    fptr.close()
