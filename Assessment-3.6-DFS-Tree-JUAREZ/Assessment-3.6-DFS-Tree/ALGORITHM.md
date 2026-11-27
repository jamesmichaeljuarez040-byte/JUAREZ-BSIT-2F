# Assessment 3.6: DFS Methods in Tree

**Name used:** JUAREZ (from Assessment 3.5)

## The Tree

```
        J
      /   \
     U     A
    / \   /
   R   E Z
```

## Algorithm

### Build the tree
1. START.
2. Create node `J` as the root.
3. Set `J.left` = `U` and `J.right` = `A`.
4. Set `U.left` = `R` and `U.right` = `E`.
5. Set `A.left` = `Z`.

### Preorder (Root -> Left -> Right)
1. If the node is empty, return.
2. Visit (record) the node.
3. Preorder the left subtree.
4. Preorder the right subtree.

### Inorder (Left -> Root -> Right)
1. If the node is empty, return.
2. Inorder the left subtree.
3. Visit (record) the node.
4. Inorder the right subtree.

### Postorder (Left -> Right -> Root)
1. If the node is empty, return.
2. Postorder the left subtree.
3. Postorder the right subtree.
4. Visit (record) the node.

### Finish
1. Call each traversal starting from the root `J`.
2. Display the three results.
3. END.

## Output

| Traversal | Result |
|-----------|--------|
| Preorder  | J -> U -> R -> E -> A -> Z |
| Inorder   | R -> U -> E -> J -> Z -> A |
| Postorder | R -> E -> U -> Z -> A -> J |
