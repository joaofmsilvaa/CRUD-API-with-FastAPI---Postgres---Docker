# Basic Task CRUD API

## Run Locally

To run this project (API + Postgres containers) run:

```bash
  docker compose up --build
```

The API will be up in:
```http
  http://localhost:8000/
```

And the Postgres container in port 5432

## API Reference

#### Get all items

```http
  GET /tasks/
```

| Parameter | Type     | Description                       |
| :-------- | :------- | :-------------------------------- |
| `search`      | `str` | **Optional**. Value to filter tasks by their name |


#### Get item

```http
  GET /tasks/{id}
```

| Parameter | Type     | Description                       |
| :-------- | :------- | :-------------------------------- |
| `id`      | `int` | **Required**. Id of item to fetch |

#### Create item

```http
  POST /tasks/
```

| Parameter | Type     | Description                       |
| :-------- | :------- | :-------------------------------- |
| `task`      | `Task` | **Required**. Task object with id, name and description |

#### Update item

```http
  PUT /tasks/{id}
```

| Parameter | Type     | Description                       |
| :-------- | :------- | :-------------------------------- |
| `id`      | `int` | **Required**. Id of item to update |
| `updated`      | `Task` | **Required**. Updated task |

#### Delete item

```http
  DELETE /tasks/{id}
```

| Parameter | Type     | Description                       |
| :-------- | :------- | :-------------------------------- |
| `id`      | `int` | **Required**. Id of item to delete |
