# Contribute component tests | Langflow Documentation

This guide outlines how to structure and implement tests for application components to ensure consistency and adequate coverage.

## File naming​

  * The test file should follow the same directory structure as the component being tested, but should be placed in the corresponding unit tests folder.

For example, if the file path for the component is , then the test file should be located at .

  * The test file name should use snake case and follow the pattern .

For example, if the file to be tested is , then the test file should be named .

## File structure​

  * Each test file should group tests into classes by component. There should be no standalone test functions in the file— only test methods within classes.
  * Class names should follow the pattern . For example, if the component being tested is , then the test class should be named .

## Imports, inheritance, and mandatory methods​

To standardize component tests, base test classes have been created and should be imported and inherited by all component test classes. These base classes are located in the file .

To import the base test classes:

These base classes enforce mandatory methods that the component test classes must implement. The base classes ensure that components built in previous versions continues to work in the current version. By inheriting from one of these base classes, the developer must define the following methods decorated with :

  * Returns the class of the component to be tested. For example:

  * Returns a dictionary with the default arguments required to instantiate the component. For example:

  * Returns a list of dictionaries representing the relationship between , , and that the tested component has had over time. This can be left empty if it is an unreleased component. For example:

## Testing component functionalities​

Once the basic structure of the test file is defined, implement test methods for the component's functionalities. The following guidelines must be followed:

  1. Test method names should be descriptive, use snake case, and follow the pattern .
  2. Each test should follow the **Arrange, Act, Assert** pattern:
     1. **Arrange** : Prepare the data.
     2. **Act** : Execute the component.
     3. **Assert** : Verify the result.

### Example​

  1. **Arrange** : Prepare the data.

It is recommended, but not mandatory, that you use the fixtures defined in the basic structure.

  2. **Act** : Execute the component.

Call the method of the component prepared during the **Arrange** step.

  3. **Assert** : Verify the result.

After executing the method, the resulting data is available for verification in the dictionary . Assertions should be clear and cover the expected outcomes.

  * File naming
  * File structure
  * Imports, inheritance, and mandatory methods
  * Testing component functionalities
    * Example