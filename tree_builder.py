class EmployeeNode:
    '''
    A class to represent a node in the binary tree.
    Attributes:
        name (str): The name of the employee.
        left (EmployeeNode): The left child node, representing the left subordinate.
        right (EmployeeNode): The right child node, representing the right subordinate.
    '''
    
    def __init__(self,name):
        self.name = name
        self.left = None
        self.right = None

class TeamTree:
    '''
    A class to represent a binary tree for managing a team structure.
    Attributes:
        root (EmployeeNode): The root node of the tree, representing the team lead.
    Methods:
        insert(manager_name, employee_name, side, current_node=None): Inserts a new employee under the specified manager.
        print_tree(node=None, level=0): Prints the tree structure starting from the given node.

    '''
    
    def __init__(self):
        self.root = None

    def print_tree(self, node=None, level=0):
        if node is None:
            if level == 0:
                node = self.root
                if node is None:
                    print("No team yet!")
                    return
        print(" " * level * 2 + node.name)
        if node.left:
           self.print_tree(node.left, level + 1)
        if node.right:
            self.print_tree(node.right, level + 1)

        
    def insert(self, supervisor_name, new_name, side, current_node = None):
        # empty tree: 1
        if self.root is None:
            print("There is no current team. Add a Team Lead")
            return
        
        # start at the team lead if not part of the recursive call
        if current_node is None:
            current_node = self.root

        # parent node found: 2
        if current_node.name == supervisor_name:
            if side == "left" and current_node.left is None:
                current_node.left = EmployeeNode(new_name)
                print(f"{new_name} added under {supervisor_name} on the left.")
                return True
            elif side == "right" and current_node.right is None:
                current_node.right = EmployeeNode(new_name)
                print(f"{new_name} added under {supervisor_name} on the right.")
                return True
            else:
                print(f"The {side} position under {supervisor_name} is occupied!!")
                return False
            
        # search subtrees: 3
        found_left = False
        found_right = False

        if current_node.left:
            found_left = self.insert(supervisor_name, new_name, side, current_node.left)

        if current_node.right:
            found_right = self.insert(supervisor_name, new_name, side, current_node.right)

        # no parent node: 4
        if not(found_left or found_right):
            if current_node == self.root:
                print("Team Lead not found in the tree.")
            return False
        return True
# Test your code here


# Test your code here
if __name__ == "__main__":
    # Test 1: Create a team tree
    team = TeamTree()
    team.root = EmployeeNode("Zak") # Zak is Team Lead
    team.print_tree()
    
    # Test 2: Add employees under Zak
    team.insert("Zak", "George", "left")
    team.insert("Zak", "Buddy", "right")
    team.print_tree()
    
    # Test 3: Add employees under George
    team.insert("George", "Martha", "left")
    team.insert("George", "Mary", "right")
    team.print_tree()
    
    # Test 4: Add employees under Buddy
    team.insert("Buddy", "Ricky", "left")
    team.insert("Buddy", "Katara", "right")
    team.print_tree()
    
    # Test 5: Try to add under non-existent supervisor
    team.insert("Nonexistent", "John", "left")
    
    # Test 6: Try to add to occupied position
    team.insert("Zak", "Henry", "left")  # George already in left
    
    # Test 7: More complex
    team.insert("Martha", "Ivy", "left")
    team.insert("Mary", "Jack", "right")
    team.print_tree()



# CLI functionality
def company_directory():
    tree = TeamTree()

    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            if tree.root:
                print("⚠️ Team lead already exists.")
            else:
                name = input("Enter team lead's name: ")
                tree.root = EmployeeNode(name)
                print(f"✅ {name} added as the team lead.")

        elif choice == "2":
            manager = input("Enter the manager's name: ")
            employee = input("Enter the new employee's name: ")
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ")
            side = side.lower()
            tree.insert(manager, employee, side)

        elif choice == "3":
            print("\n🌳  Current Team Structure:")
            tree.print_tree()

        elif choice == "4":
            print("Good Bye!")
            break
        else:
            print("❌ Invalid option. Try again.")

if __name__ == "__main__":
    company_directory()


"""
Design Memo
    How did recursive insertion work?
        The recursive insertion algorithm worked by traversin the tree fstructure to locate the target manager 
        as indicated by user. When inserting new empoyee, the method the method begins at the root node and checks 
        if the current node matches the specified supervisor name. If a match is found, it attempts to place the 
        new employee in the requested left or right position, provided that spot is available. If no match is found 
        at the current node, the algorithm recursively searches the left subtree first, then the right subtree. This 
        depth-first search approach ensures we explore all possible paths to find the target manager. The recursion 
        naturally handles the hierarchical nature of organizational structures, mirroring how we would mentally 
        navigate a company directory.

    What challenges did you face when finding the right spot for a new employee?
        Several challenges emerged during implementation. First, ensuring the recursion properly backtracked without 
        redundant searches required careful management of the search flow. I initially encountered issues with duplicate 
        right subtree searches that needed optimization. Second, handling edge cases like non-existent supervisors 
        required tracking when we had exhausted the entire tree without success. The base case detection needed refinement 
        to distinguish between "still searching" and "supervisor not found." Third, managing occupied positions demanded 
        clear error messaging to inform users why insertion failed. The recursive logic also had to account for the 
        possibility that a supervisor might appear multiple times in different branches, though our implementation 
        prioritizes the first occurrence found.

    When might trees be preferable to other data structures in real-world systems?
        Trees are best in scenarios requiring hierarchical data representation and efficient searching. In organizational 
        charts, trees naturally model reporting structures where each employee has specific subordinates. File systems 
        use tree structures to represent directories and subdirectories, enabling quick navigation and organization. 
        Database indexing often employs B-trees for efficient data retrieval. Decision-making systems use trees to 
        represent possible outcomes and choices. Compared to linear structures, trees provide O(log n) (i think?) search times in 
        balanced scenarios and intuitively represent parent-child relationships. Their hierarchical nature makes them ideal 
        for any system where data has inherent ranking, dependency, or organizational structure that would not be ideal 
        to represent with flat data structures like arrays or lists.
"""