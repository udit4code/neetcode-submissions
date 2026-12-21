/**
 * Definition for a binary tree node.
 * type TreeNode struct {
 *     Val int
 *     Left *TreeNode
 *     Right *TreeNode
 * }
 */

// We will use postorder DFS traversal recursively under the hood
func getLongestPathNodeCountFromCurrentNodeToAnyLeaf(currentNode *TreeNode, diameterNodeCount *int) int {
	if currentNode == nil {
		return 0
	}
	// First, recursively collect the values from the left and the right subtrees
	fromLeft := getLongestPathNodeCountFromCurrentNodeToAnyLeaf(currentNode.Left, diameterNodeCount)
	fromRight := getLongestPathNodeCountFromCurrentNodeToAnyLeaf(currentNode.Right, diameterNodeCount)
	// Get length of path across the 2 subtrees : Leaf in Left Subtree -> currentNode -> Leaf in Right Subtree
	across := fromLeft + 1 + fromRight
	// Get maximum length from currentNode
	longestPathFromCurrentNode := max(fromLeft, fromRight) + 1 
	// Update the global diameter tracker
	*diameterNodeCount = max(*diameterNodeCount, max(across, longestPathFromCurrentNode))
	return longestPathFromCurrentNode
}
func diameterOfBinaryTree(root *TreeNode) int {
    if root == nil {
		return 0
	}
	diameterNodeCount := 0
	getLongestPathNodeCountFromCurrentNodeToAnyLeaf(root, &diameterNodeCount)
	// A Path consisting of x nodes will have a length of x - 1.  
	// Eg : A - B - C has length of 2, due to 2 edges : AB and BC . 
	return diameterNodeCount - 1
}

