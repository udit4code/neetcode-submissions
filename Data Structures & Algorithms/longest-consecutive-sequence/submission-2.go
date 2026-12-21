func longestConsecutive(nums []int) int {
	// Using HashMap
	n := len(nums)
	if n > 0 {
		hashSet := map[int]struct{}{}
		for _, num := range nums {
			hashSet[num] = struct{}{}
		}
		lcsLen := 0
		for _, num := range nums {
			streakLen := 0
			current := num
			for {
				_, currFound := hashSet[current]
				if !currFound {
					break
				} else {
					streakLen += 1
					current += 1
				}
			}
			lcsLen = max(lcsLen, streakLen)
		}
		return lcsLen
	}
	return 0
}
