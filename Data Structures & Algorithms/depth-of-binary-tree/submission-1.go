/**
 * Definition for a binary tree node.
 * type TreeNode struct {
 *     Val int
 *     Left *TreeNode
 *     Right *TreeNode
 * }
 */

// We are using DFS recursively (PostOrder Traversal)
func getDepthOfCurrentNode(currentNode *TreeNode, maxDepthSoFar *int) int {
	if currentNode != nil {
		// Recursively, get the depths of the Left and the Right Children
		depthFromLeftSubtree := getDepthOfCurrentNode(currentNode.Left, maxDepthSoFar)
		depthFromRightSubtree := getDepthOfCurrentNode(currentNode.Right, maxDepthSoFar)
		// Deduce the currentNode's depth from its Left and Right Children's depths. 
		currentDepth := 1 + max(depthFromLeftSubtree, depthFromRightSubtree)
		// Update Global MaxDepth if needed
		if currentDepth > *maxDepthSoFar {
			*maxDepthSoFar = currentDepth
		}
		return currentDepth
	}
	return 0
}
func maxDepth(root *TreeNode) int {
    if root != nil {
		maxDepthSoFar := 0
		getDepthOfCurrentNode(root, &maxDepthSoFar)
		return maxDepthSoFar
	}
	return 0
}
