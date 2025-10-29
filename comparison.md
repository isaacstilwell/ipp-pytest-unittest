# Comparison
|  | unittest | pytest |
|----------|----------|----------|
| Accessibility | Comes with default modules; no installation, no new dependencies | Requires installation and creates new project dependencies |
| Overhead | Always requires class structure and requires inheritance. Prefers superclass methods over python defaults. | Supports class structure, but is not required. Supports native python `assert` function, but still has many package-specific methods and classes. |
| Features | More limited feature set; harder to set up complex test scnearios. Only works with unittest-specific tests | More complete feature set supporting more complicated tests. Compatible with unittest files as well as pytest files. |
| Readability* | Required modularity makes tests easier to read. | Fixtures, parametrize, and support for different file structures may make tests harder to read. |