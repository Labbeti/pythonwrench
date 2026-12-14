# Change log

All notable changes to this project will be documented in this file.

## [0.6.10] UNRELEASED
### Fixed
- yaml loading with def
- argparse integration with InitVar
- argparse integration with init=False
- argparse integration with nested optional dcls
- argparse integration with optional nested field missing.

## [0.6.9] 2026-11-21
### Added
- Support Python 3.15.
- `hash_str`, `hash_bytes` and `hash_bytes_buffer` functions.
- Function `parse_args_using_dataclass` now supports metadata doc options.
- `key` arg in `filter_iter_with_patterns`.
- Serialisation function for YAML files.
- `on_exists` option for serialization fns.
- `module_fallback` option to `import_if_available` fn.
- support for TypeAliasType in `isinstance_generic`.

### Modified
- Update code format with ruff 0.16.10.
- Add check for `field.kw_only` with positional argument.

### Fixed
- Option value `posonly_for_required=True` in `parse_args_using_dataclass`.


## [0.6.8] 2026-10-26
### Added
- `remove_children` function to remove all content of a directory.
- `filter_dict_with_patterns` function.
- `parse_args_using_dataclass` and `add_dataclass_fields_to_parser` functions now supports nested dataclasses with subparsers.

### Modified
- `Version` is now converted to str by default in `as_builtin`.
- `isinstance_generic` now raises explicit exception when forwarded ref is given.


## [0.6.7] 2026-09-07
### Added
- `on_error` and `default` arguments to `load_json`, `load_pickle`, `load_jsonl` functions.
- `posonly_for_required` argument for `parse_args_using_dataclass`.

### Fixed
- `setup_logging_level` when stderr is not set in root logger.


## [0.6.6] 2026-08-20
### Fixed
- `setup_logging_level` isinstance check.


## [0.6.5] 2026-08-20
### Added
- `return_single_namespace` option for `parse_args_using_dataclass` function.
- Context manager for `Ticker` class.

### Modified
- Allow argument `stream` to be None or root_logging_stream customize handlers set in setup_logging functions.


## [0.6.4] 2026-08-17
### Added
- Function `parse_args_using_dataclass` can now handle multiple dataclass at once.
- Function `parse_args_using_dataclass` now has option `bool_action`.


## [0.6.3] 2026-08-06
### Added
- Handle `Enum`, `Path`, and add `register_parser_fn` decorator for `parse_to_type`.
- `isinstance_generic` now supports parametrized `Callable`.

### Modified
- Replace build backend `setuptools` by `hatchling`.


## [0.6.2] 2026-07-30
### Added
- `dataclassdict` decorator and `add_dict_method` function to create dataclass+dict classes.

### Modified
- `add_dataclass_fields_to_parser` now supports mixed union and literals types.

### Fixed
- Typing for `function_alias`, `deprecated_alias` and `deprecated_function` decorators.


## [0.6.1] 2026-07-25
### Added
- `list_parsing` argument value `"brackets"` to `add_dataclass_fields_to_parser`.
- `pre_fn` and `post_fn` args to `function_alias`, `deprecated_alias` and `deprecated_function`.
- `ModulePlacerholder` and `import_if_available`

### Fixed
- Minor compatibilities with python 3.8.


## [0.6.0] 2026-07-24
### Added
- Add `_fill_all_arguments` option to `filter_and_call`.
- Add `parse_args_using_dataclass` function to parse program arguments using dataclass.

### Modified
- Move CSV, JSON, JSONL and PICKLE functions to new `serialization` module.
- Default value for `key_mode` in `dict_list_to_list_dict` is now `"same"` to match `list_dict_to_dict_list`.

### Fixed
- `Ticker` class in global context.
- `is_special_form` and `is_parametrized` now supports objects with custom `__contains__`, like ndarray or DataFrames.


## [0.5.2] 2026-07-02
### Modified
- `lazy-loader` package is now optional.

### Fixed
- `Placeholder` and `requires_packages` in global context.
- `as_builtin`  now support conversions of dataclasses attributes, without converting to dict with `dataclasses.asdict`.


## [0.5.1] 2026-06-19
### Added
- Argument `by` to `sorted_dict` function.
- `Ticker` class.
- `SupportsIter` alias of `Iterable`.
- `is_parameterized`, `is_collection_alias`, `is_special_form` functions.

### Modified
- Checksum can apply to `date`, `datetime`, parametrized types, collections aliases and special forms.


## [0.5.0] 2026-03-05
### Modified
- Change default store mode to `"outputs_only"` in disk cache.
- Change default `fn_name` to function name instead of fully qualified name in disk cache.
- Lazily load imports if `lazy_loader` package is available.


## [0.4.10] 2026-02-09
### Fixed
- Disk cache custom keywords arguments for cache filename.


## [0.4.9] 2026-02-06
### Fixed
- `Version` now ignores buildmetadata when comparing versions.


## [0.4.8] 2026-02-06
### Added
- `checksum_any` now supports `Enum` instances.


### Fixed
- Missing global typing imports.


## [0.4.7] 2026-02-01
### Modified
- Disk cache functions now detect saving backend when custom load/dump functions are provided.

### Fixed
- `Callable` in `isinstance_generic` check.


## [0.4.6] 2026-01-09
### Added
- `cache_fname_fmt` can now be a custom callable formatter.


## [0.4.5] 2026-01-09
### Fixed
- Documentation build with constraint `sphinx<9.0.0`.


## [0.4.4] 2026-01-09
### Added
- `SizedGenerator` class wrapper.
- `executor_kwds` argument to `ThreadPoolExecutorHelper` class.
- `cache_fname_fmt` argument in `disk_cache` now supports inputs arguments values to name the cache file.


## [0.4.3] 2025-12-13
### Added
- `as_builtin` now supports `datetime.date` instances.
- `check_only_first` argument in `isinstance_generic` function.
- `filter_with_patterns` function.
- `skipfiles`, `include` and `sort` to `tree_iter` function.
- `SupportsGetitem` protocols now has `T_Index` typevar set to `Any` instead of `int` by default.
- `SupportsGetitem2`, `SupportsGetitemLen2` and `SupportsGetitemIterLen2` protocols with generic parameters in reversed order to match `Mapping[key, value]` order.
- `ThreadPoolExecutorHelper` class.
- `SupportsMatmul` typing class.
- `reduce_matmul` function.


## [0.4.2] 2025-10-16
### Fixed
- `get_argnames` and `filter_and_call` functions when argument `fn` contains arguments with default values.


## [0.4.1] 2025-09-11
### Added
- `SupportsGetitem` protocol.
- All `SupportGetitem`-based protocols now accept a second generic to specify idx type.
- `seed` option to `randstr` function.

### Modified
- `checksum_any` computation with `set` and `frozenset` objects no longer require to sort elements.

### Fixed
- Default value for `T_Index` typevar for protocol that specify `__getitem__` method.
- `reload_editable_submodules` when no editable submodule is imported.


## [0.4.0] 2025-07-18
### Added
- `duplicate_list` function to duplicate elements in a list.
- `loads`, `save`, `read` functions for CSV, JSON and PICKLE.
- JSONL file format support.
- `str_to_type` and `parse_to` functions to convert any argparse argument to builtin value.
- `requires_packages` decorator to avoid calling a function that requires an optional dependency.

### Modified
- `deprecated_function` decorator can be used without parenthesis.

### Fixed
- `disk_cache_decorator` typing.
- `priority` argument in `register` method of `_FunctionRegistry` class.
- `get_argnames` returns when function contains local variables.


## [0.3.0] 2025-06-29
### Added
- `check_args_type` decorator.

### Modified
- `as_builtin` now converts `collections.Counter` instances.

### Fixed
- `as_builtin` now converts correctly `Mapping` instances.
- `register_checksum_fn` now accepts `priority` arg.


## [0.2.0] 2025-06-25
### Added
- Python 3.8 support.
- `T_BuiltinNumber` and `T_BuiltinScalar` are covariant by default.
- `SupportsLen` protocol.
- `randstr` now support a range of sizes.
- `as_builtin` function to convert object to built-in equivalent recursively.

### Modified
- `disk_cache_decorator` now supports custom saving backend fns.


## [0.1.0] 2025-06-21
### Added
- Initial modules from `pyoutil` module contained in [torchoutil](https://github.com/Labbeti/torchoutil) project.
