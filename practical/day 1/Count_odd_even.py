# question link = https://www.geeksforgeeks.org/problems/count-odd-even/0


class Solution:
	def countOddEven(self, arr):
		#Code here
		even_cnt = 0
		odd_cnt = 0

		for number in arr:
			if number %2 == 0:
				even_cnt += 1
			else:
				odd_cnt += 1
		return odd_cnt,even_cnt
		