# This program prints a mirrored annd hollow pyramid of specified height

"""
How many levels do you want? 0
Please input a positive integer.

How many levels do you want? -1
Please input a positive integer.

How many levels do you want? 3
    * 
  * * 
* * * 


How many levels do you want? 7
  0 1 2 3 4 5 6 (j)
0             *    6 space + 1*
1           * *    5 space + 1* + 0 Space + 1*
2         *   *    4 space + 1* + 1 space + 1*
3       *     *    3 space + 1* + 2 space + 1*
4     *       *    2 space + 1* + 3 space + 1*
5   *         *    1 space + 1* + 4 space + 1*
6 * * * * * * *    0 space + 7*
(i)

if i == level - 1 or j == level - 1 or i + j == level - 1

"""

levels = int(input("How many levels do you want? "))
if levels < 1:
    print("Please input a positive integer.")
else:
    for i in range(levels):
        for j in range(levels):
            if i == levels - 1 or j == levels - 1 or i + j == levels - 1:
                print("* ", end="")
            else:
                print("  ", end="")
        print()