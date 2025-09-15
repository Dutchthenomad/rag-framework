# Contributing to RAG Framework

Thank you for your interest in contributing to the RAG Framework! This guide will help you get started with development and ensure consistent, high-quality contributions.

## 🚀 Quick Start

### Prerequisites

- **Docker** & **Docker Compose** (v3.8+)
- **Python** 3.11+
- **Git** for version control
- **OpenRouter API Key** ([Get yours here](https://openrouter.ai/))

### Development Setup

1. **Fork and clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/rag-framework.git
   cd rag-framework
   ```

2. **Configure environment**
   ```bash
   cp .env.template .env
   # Edit .env and add your OPENROUTER_API_KEY
   ```

3. **Start development environment**
   ```bash
   docker-compose up -d
   ```

4. **Verify all services are running**
   ```bash
   ./scripts/testing/health-check.sh
   ```

## 🏗️ Development Workflow

### Branch Strategy

- **`main`** - Production-ready code, protected branch
- **`develop`** - Integration branch for features
- **`feature/feature-name`** - Feature development branches
- **`bugfix/issue-description`** - Bug fix branches
- **`hotfix/critical-fix`** - Critical production fixes

### Making Changes

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow coding standards (see below)
   - Add tests for new functionality
   - Update documentation as needed

3. **Test your changes**
   ```bash
   # Run all tests
   ./scripts/testing/run-tests.sh
   
   # Test specific service
   pytest tests/unit/test_gptme.py
   
   # Integration tests
   pytest tests/integration/
   ```

4. **Commit with conventional commits**
   ```bash
   git commit -m "feat: add new orchestration workflow"
   git commit -m "fix: resolve memory persistence issue"
   git commit -m "docs: update API documentation"
   ```

5. **Push and create Pull Request**
   ```bash
   git push origin feature/your-feature-name
   ```

## 📝 Coding Standards

### Python Code Style

- **PEP 8** compliance for all Python code
- **Type hints** for function parameters and return values
- **Docstrings** for all public functions and classes
- **Black** formatting with line length 88
- **isort** for import organization

```python
def process_memory_query(
    query: str, 
    user_id: str, 
    limit: int = 10
) -> List[MemoryResult]:
    """
    Process a memory query and return relevant results.
    
    Args:
        query: The search query string
        user_id: Unique identifier for the user
        limit: Maximum number of results to return
        
    Returns:
        List of memory results sorted by relevance
    """
    # Implementation here
    pass
```

### API Design

- **RESTful** endpoints following OpenAPI 3.0 specification
- **Consistent** error handling with proper HTTP status codes
- **Comprehensive** request/response validation using Pydantic
- **Pagination** for list endpoints
- **Health checks** on `/health` for all services

### Docker Best Practices

- **Multi-stage builds** for optimized image size
- **Non-root users** for security
- **Health checks** for all services
- **Minimal base images** (Alpine or slim variants)
- **Environment variables** for configuration

## 🧪 Testing Guidelines

### Test Structure

```
tests/
├── unit/                   # Unit tests for individual components
│   ├── test_gptme.py      # GPTme service tests
│   ├── test_langgraph.py  # LangGraph orchestrator tests
│   └── test_mem0.py       # Mem0 memory service tests
├── integration/           # Service-to-service integration tests
│   ├── test_langgraph_mem0.py
│   ├── test_langgraph_gptme.py
│   └── test_end_to_end.py
└── fixtures/              # Test data and configurations
```

### Writing Tests

- **Unit tests** should test individual functions/classes in isolation
- **Integration tests** should test service interactions
- **End-to-end tests** should test complete workflows
- **Mocking** external dependencies appropriately
- **Test coverage** should be maintained above 80%

```python
import pytest
from unittest.mock import Mock, patch

def test_memory_search_success():
    """Test successful memory search operation."""
    # Given
    mock_memory = Mock()
    mock_memory.search.return_value = [{"content": "test", "score": 0.9}]
    
    # When
    result = search_memories("test query", user_id="user123")
    
    # Then
    assert len(result) == 1
    assert result[0]["content"] == "test"
```

## 📚 Documentation

### Required Documentation

- **API Documentation** - Update OpenAPI specs for endpoint changes
- **Architecture Documentation** - Update system diagrams for structural changes
- **README Updates** - Keep the main README current with new features
- **Changelog** - Document breaking changes and new features

### Documentation Style

- **Clear and concise** language
- **Code examples** for complex concepts
- **Architecture diagrams** using Mermaid syntax
- **Step-by-step tutorials** for setup and usage

## 🔒 Security Guidelines

### API Key Management

- **Never commit** API keys or secrets to version control
- **Use environment variables** for all sensitive configuration
- **Validate** all user inputs to prevent injection attacks
- **Implement** proper authentication and authorization

### Container Security

- **Non-root users** in all containers
- **Minimal permissions** for container operations
- **Regular updates** for base images and dependencies
- **Security scanning** with tools like Trivy or Clair

## 🚀 Deployment Considerations

### Environment Compatibility

- **Local development** - Docker Compose with hot reload
- **Staging** - Kubernetes with resource limits
- **Production** - Kubernetes with high availability and monitoring

### Performance Guidelines

- **Async operations** for I/O bound tasks
- **Connection pooling** for database connections
- **Caching strategies** for frequently accessed data
- **Resource limits** appropriate for each service

## 📊 Monitoring and Observability

### Logging

- **Structured logging** using JSON format
- **Correlation IDs** for request tracing
- **Appropriate log levels** (DEBUG, INFO, WARNING, ERROR)
- **No sensitive information** in logs

### Metrics

- **Health check endpoints** for all services
- **Performance metrics** for critical operations
- **Error rate monitoring** for failure detection
- **Resource utilization** tracking

## 🐛 Bug Reports

When reporting bugs, please include:

- **Clear description** of the issue
- **Steps to reproduce** the problem
- **Expected vs actual behavior**
- **Environment details** (OS, Docker version, etc.)
- **Relevant logs** or error messages

Use our [bug report template](.github/ISSUE_TEMPLATE/bug_report.md) for consistency.

## 💡 Feature Requests

For new features, please:

- **Check existing issues** to avoid duplicates
- **Describe the use case** and problem being solved
- **Propose a solution** if you have ideas
- **Consider backwards compatibility**

Use our [feature request template](.github/ISSUE_TEMPLATE/feature_request.md).

## 🎯 Pull Request Guidelines

### Before Submitting

- [ ] All tests pass (`./scripts/testing/run-tests.sh`)
- [ ] Code follows style guidelines
- [ ] Documentation is updated
- [ ] Commit messages follow conventional commit format
- [ ] Branch is up to date with main

### Pull Request Checklist

- [ ] **Title** clearly describes the change
- [ ] **Description** explains the motivation and approach
- [ ] **Tests** are included for new functionality
- [ ] **Documentation** is updated appropriately
- [ ] **Breaking changes** are clearly noted
- [ ] **Screenshots** included for UI changes

### Review Process

1. **Automated checks** must pass (CI/CD pipeline)
2. **Code review** by at least one maintainer
3. **Testing** in staging environment if applicable
4. **Approval** and merge by maintainer

## 🤝 Community Guidelines

- **Be respectful** and inclusive in all interactions
- **Provide constructive feedback** in code reviews
- **Help newcomers** get started with the project
- **Follow** the [Code of Conduct](CODE_OF_CONDUCT.md)

## 📞 Getting Help

- **Documentation** - Check the [docs/](docs/) directory first
- **GitHub Issues** - For bug reports and feature requests
- **GitHub Discussions** - For questions and general discussion
- **Discord** - Real-time chat with the community (link in README)

## 🏆 Recognition

Contributors will be recognized in:

- **CONTRIBUTORS.md** file
- **Release notes** for significant contributions
- **GitHub contributors graph**
- **Project documentation** for major features

Thank you for contributing to RAG Framework! 🚀