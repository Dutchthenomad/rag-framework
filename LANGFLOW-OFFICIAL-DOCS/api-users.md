# Users endpoints | Langflow Documentation

Use the endpoint to manage user accounts in Langflow.

## Add user​

Create a new user account with a given username and password.

Requires authentication as a superuser if the Langflow server has authentication enabled.

The request returns an object describing the new user. The user's UUID is stored in in the Langflow database, and returned as in the API response. This key is specifically for Langflow user management.

Result

## Get current user​

Retrieve information about the authenticated user.

Result

## List all users​

Get a paginated list of all users in the system.

Requires authentication as a superuser if the Langflow server has authentication enabled.

Result

## Update user​

Modify an existing user's information with a PATCH request.

Requires authentication as a superuser if the Langflow server has authentication enabled.

This example activates the specified user's account and makes them a superuser:

Result

## Reset password​

Change the specified user's password to a new secure value.

Requires authentication as the target user.

Result

## Delete user​

Remove a user account from the system.

Requires authentication as a superuser if the Langflow server has authentication enabled.

Result

  * Add user
  * Get current user
  * List all users
  * Update user
  * Reset password
  * Delete user