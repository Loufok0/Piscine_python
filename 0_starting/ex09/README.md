### installing tools
```python
python -m pip install --upgrade build
```

### build packages
```python
python -m build
```

It'll produce this directory:

```
dist/
├── ft_package-0.0.1.tar.gz
└── ft_package-0.0.1-py3-none-any.whl
```

### Then you can:

```sh
pip install ./dist/ft_package-0.0.1.tar.gz

#or

pip install ./dist/ft_package-0.0.1-py3-none-any.whl
```

### Uninstalling package

```sh
pip uninstall ft_package
```
