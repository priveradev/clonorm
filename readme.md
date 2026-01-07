# ORM Clone Inspired by Prisma API

## Description
This is an ORM (Object-Relational Mapping) clone inspired by the Prisma API, implemented in pure Python. The project is designed to provide a lightweight and intuitive way to interact with databases using Python.

## Features
- **Pure Python Implementation**: No dependencies on external libraries.
- **Support for SQLite**: Initial release includes support for SQLite databases.
- **Extensible**: Additional database backends (e.g., PostgreSQL, MySQL) will be supported in future stages.

## Installation
To install the ORM clone, you can use `pip`:

```bash
pip install clonorm
```

## Usage

### Importing the ORM
To start using the ORM, you need to import it into your Python project:

```python
from orm_clone import ModelLoader
```

### Loading Models from YAML Files
You can load models from YAML files using the `ModelLoader` class. Here is an example of how to do this:

```python
loader = ModelLoader('path/to/your/models.yml')
model = loader.get_model('YourModelName')
```

### Example YAML File
Here is an example of a YAML file that you can use to define your models:

```yaml
User:
  name: string
  email: string
  age: integer

Post:
  title: string
  content: string
  author_id: foreign_key(User.id)
```

## Development Environment

A `Makefile` is provided to help you set up a development environment. You can use the following commands:

### Setup Development Environment

To create a virtual environment and install the necessary dependencies, use the following command:

```bash
make setup
```

This will create a `venv` directory in your project and activate it.


## Testing

To run the tests for this project, you can use `pytest`. Ensure that you have the necessary dependencies installed:

```bash
make setup
```

### Running Tests

To run the tests, you can use the following command:

```bash
make testing
```

This will execute all the tests in the `tests` directory using `pytest`.


## Contributing
Contributions are welcome! If you find a bug, please open an issue. For new features, consider opening a discussion.

### Steps to Contribute
1. Fork the repository.
2. Create a new branch for your feature or bug fix (`git checkout -b feature/your-feature`).
3. Make your changes and commit them with descriptive messages (`git commit -m 'Your descriptive message'`).
4. Push your changes to your forked repository (`git push origin feature/your-feature`).
5. Open a pull request from your forked repository to the main branch of this repository.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments
Special thanks to the Prisma team and all contributors who inspired this project.