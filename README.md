1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem class is an abstract class that defines the rules of all the inherited class from this, It forces its child classes to implement the late_fee() function of its own. If DVD forgets to write late_fee() it throws an error asking the user to implement the abstact function


2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

item.__available is a private attribute and can only be implemented in its own class and is_available() acts a getter instead of directly accessing the variable to know whether the borrowed item is still availale

3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_tems is a class variable that is available to all its instances and subclasses, and tracks the total number of items created. self.title is a attribute for the object created and has a value for each object created

