# Contribute components | Langflow Documentation

New components are added as objects of the [](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/custom/custom_component/component.py) class.

Dependencies are added to the [pyproject.toml](https://github.com/langflow-ai/langflow/blob/main/pyproject.toml#L148) file.

## Contribute an example component to Langflow​

Anyone can contribute an example component. For example, to create a new data component called **DataFrame processor** , follow these steps to contribute it to Langflow.

  1. Create a Python file called .
  2. Write your processor as an object of the [](https://github.com/langflow-ai/langflow/blob/main/src/backend/base/langflow/custom/custom_component/component.py) class. You'll create a new class, , that will inherit from and override the base class's methods.

  3. Define class attributes to provide information about your custom component:

  * : A user-friendly name shown in the visual editor.
  * : A brief description of what your component does.
  * : A link to detailed documentation.
  * : An emoji or icon identifier for visual representation. For more information, see [Contributing bundles](/contributing-bundles#add-the-bundle-to-the-frontend-folder).
  * : An optional integer to control display order. Lower numbers appear first.
  * : An optional internal identifier that defaults to class name.

  4. Define the component's interface by specifying its inputs, outputs, and the method that will process them. The method name must match the field in your outputs list, as this is how Langflow knows which method to call to generate each output. This example creates a minimal custom component skeleton. For more information on creating your custom component, see [Create custom Python components](/components-custom-components).

  5. Save the to the directory. This example adds a data component, so add it to the directory.

  6. Add the component dependency to as . You can view the [/data/**init**.py](https://github.com/langflow-ai/langflow/blob/dev/src/backend/base/langflow/components/data/__init__.py) in the Langflow repository.

  7. Add any new dependencies to the [pyproject.toml](https://github.com/langflow-ai/langflow/blob/main/pyproject.toml#L20) file.

  8. Submit documentation for your component. For this example component, you would submit documentation to the [Data components page](https://github.com/langflow-ai/langflow/blob/main/docs/docs/Components/components-data.mdx).

  9. Submit your changes as a pull request. The Langflow team will review, suggest changes, and add your component to Langflow.

## Best practices for modifying components​

When creating or updating components, follow these best practices to maintain backward compatibility and ensure a smooth experience for users.

### Don't rename the class or attribute​

Changing the class name or the attribute breaks the component for all existing users. This happens because the frontend tests the attribute, which is set to the class' name or the attribute. If these names change, the component effectively becomes a new component, and the old component disappears.

Instead, do the following:

  * Change only the display name if the old name is unclear.
  * Change only the display name if functionality changes but remains related.
  * If a new internal name is necessary, mark the old component as and create a new component.

For example:

### Don't remove fields and outputs​

Removing fields or outputs can cause edges to disconnect and change the behavior of components.

Instead, mark fields as and keep them in the same location. If removal is absolutely necessary, you must define and document a migration plan. Always clearly communicate any changes in the field's information to users.

### Maintain outdated components as legacy​

When updating components, create them as completely separate entities while maintaining the old component as a legacy version. Always ensure backward compatibility and never remove methods and attributes from base classes, such as .

### Favor asynchronous methods​

Always favor asynchronous methods and functions in your components. When interacting with files, use and for better performance and compatibility.

### Include tests with your component​

Include tests for your changes using classes. For more information, see [Contribute component tests](/contributing-component-tests).

### Documentation​

When documenting changes in pull requests, clearly explain _what_ changed, such as display name updates or new fields, _why_ it changed, such as improvements or bug fixes, and the _impact_ on existing users.

For example:

Example PR

## Example pull request flow​

  1. Create or update a component. Maintain the class name and attribute if the purpose remains the same. Otherwise, create a new component and move the old component to .
  2. Add tests. Create tests using one of the classes. For more information, see [Contribute component tests](/contributing-component-tests).
  3. Flag outdated fields and outputs as and keep them in the same location to ensure backward compatibility.
  4. Document your changes. Include migration instructions if breaking changes occur.

  * Contribute an example component to Langflow
  * Best practices for modifying components
    * Don't rename the class or attribute
    * Don't remove fields and outputs
    * Maintain outdated components as legacy
    * Favor asynchronous methods
    * Include tests with your component
    * Documentation
  * Example pull request flow