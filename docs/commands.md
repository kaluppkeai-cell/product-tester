# Commands Reference

## /product-test

Main command. Runs a full persona-based product test.

```
/product-test --url URL --persona PERSONA --mode MODE [--phase PHASE] [--competitors] [--output DIR]
```

**Parameters:**
- `--url` (required): URL of the application to test
- `--persona`: rookie | intermediate | expert | all (default: all)
- `--mode`: spec-validation | explorativ | phase-test (default: spec-validation)
- `--phase`: I | II | III | IV (only with mode=phase-test)
- `--competitors`: Enable automatic competitor research before testing
- `--output`: Output directory for reports (default: reports/)

## /spec-check

Extract testable requirements from a product specification.

```
/spec-check --spec PATH [--output PATH]
```

## /phase-test

Test features from a specific development phase.

```
/phase-test --phase PHASE --spec PATH --url URL [--persona PERSONA]
```
