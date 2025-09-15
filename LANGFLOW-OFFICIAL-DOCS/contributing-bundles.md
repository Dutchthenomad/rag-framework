# Contribute bundles | Langflow Documentation

Bundles are groups of components that are related to a specific service provider.

Follow these steps to add components to the **Bundles** section of the **Components** menu in the Langflow visual editor.

Example adds a new bundle named .

## Add the bundle to the backend folder​

  1. Navigate to the backend directory in the Langflow repository and create a new folder for your bundle. The path for your new component is . You can view the [components folder](https://github.com/langflow-ai/langflow/tree/main/src/backend/base/langflow/components) in the Langflow repository.

  2. Within the newly created folder, add the following files:

  * — This file contains the backend logic for the new bundle. Create multiple files for multiple components.
  * — This file initializes the bundle components. You can use any existing as an example to see how it should be structured.

For an example of adding multiple components in a bundle, see the [Notion](https://github.com/langflow-ai/langflow/tree/main/src/backend/base/langflow/components/Notion) bundle.

## Add the bundle to the frontend folder​

  1. Navigate to the frontend directory in the Langflow repository to add your bundle's icon. The path for your new component icon is You can view the [icons folder](https://github.com/langflow-ai/langflow/tree/main/src/frontend/src/icons) in the Langflow repository. To add your icon, create **three** files inside the folder.

  2. In the folder, add the raw SVG file of your icon, such as .

tip

To convert the SVG file to JSX format, you can use an online tool like SVG to JSX. It's highly recommended to use the original, lighter version of the SVG.

  3. In the folder, add the icon as a React component in JSX format, such as .

  4. Update the JSX file to include the correct component name and structure. Ensure you include the spread operator in your JSX file. For example, here is :

  5. In the folder, add the React component itself in TypeScript format, such as . Ensure the icon's React component name corresponds to the JSX component you just created, such as :

  6. To link your new bundle to the frontend, open . You can view the [lazyIconImports.ts](https://github.com/langflow-ai/langflow/blob/main/src/frontend/src/icons/lazyIconImports.ts) in the Langflow repository.

  7. Add the name of your icon, which should match the icon name you used in the file. For example:

  8. To add your bundle to the **Bundles** menu, edit the [ array](https://github.com/langflow-ai/langflow/blob/main/src/frontend/src/utils/styleUtils.ts#L231) in .

Add an object to the array with the following keys:

     * : The text label shown in the Langflow visual editor
     * : The name of the folder you created within the directory
     * : The name of the bundle's icon that you defined in the previous steps

For example:

## Update bundle components with icons​

In your component bundle, associate the icon variable with your new bundle.

In your file, in the component class, include the icon that you defined in the frontend. The must point to the directory you created for your icons within the directory. For example:

## Ensure the application builds your component bundle​

  1. To rebuild the backend and frontend, run .

  2. Refresh the frontend application. Your new bundle called is available in the **Components** menu in the visual editor.

  * Add the bundle to the backend folder
  * Add the bundle to the frontend folder
  * Update bundle components with icons
  * Ensure the application builds your component bundle