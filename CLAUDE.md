# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Simple Python calculator application with a CLI interface and comprehensive test suite. The project consists of:
- `calculator.py`: Calculator class with basic arithmetic operations (add, subtract, multiply, divide) and input validation
- `test_calculator.py`: unittest test suite with comprehensive test coverage

## Architecture

The `Calculator` class uses a private `_validate_numbers()` method to ensure type safety across all operations. The `main()` function provides an interactive CLI loop for user input.

## Development Commands

### Running the Calculator
```bash
python3 calculator.py
```

### Running Tests
```bash
# Run all tests
python3 -m unittest test_calculator.py

# Run with verbose output
python3 -m unittest test_calculator.py -v

# Run a specific test class
python3 -m unittest test_calculator.TestCalculator

# Run a specific test method
python3 -m unittest test_calculator.TestCalculator.test_add
```

### Running Tests Directly
```bash
python3 test_calculator.py
```
