import "slices"

func groupAnagrams(strs []string) [][]string {
	// Step 1 : Compute a hashmap, where key = sorted form of each word and value = slice of all words that map to the same key
	anagramMap := make(map[string][]string)
	for _, word := range strs {
		// In GoLang, strings are immutable. 
		// So, we need to convert immutable string into a mutable datatype (a slice of bytes) so that it can be sorted.  
		b := []byte(word)
		slices.Sort(b)
		// Convert back the sorted bytes into an immutable string, because slice of bytes are not comparable and hence, cannot be used as keys in a Golang Map. 
		key := string(b)
		anagramMap[key] = append(anagramMap[key], word)
	}

	// Step 2 : Prepare the final result 
	result := make([][]string, 0, len(anagramMap))
	for _, group := range anagramMap {
		result = append(result, group)             
	}
	return result
}
