#!/usr/bin/env python3
"""
Example Python File for Code Editor IDE
Demonstrates various Python features and coding patterns
"""

import os
import sys
import json
from typing import List, Dict, Optional
from datetime import datetime

class ExampleClass:
    """A simple example class to demonstrate OOP concepts."""
    
    def __init__(self, name: str, value: int = 0):
        """Initialize the example class.
        
        Args:
            name (str): The name of the instance
            value (int): The initial value
        """
        self.name = name
        self.value = value
        self._private_var = "private"
        
    def get_info(self) -> Dict[str, any]:
        """Get information about the instance.
        
        Returns:
            Dict containing name and value
        """
        return {
            "name": self.name,
            "value": self.value,
            "timestamp": datetime.now().isoformat()
        }
        
    def increment(self, amount: int = 1) -> int:
        """Increment the value by the specified amount.
        
        Args:
            amount (int): Amount to increment by
            
        Returns:
            The new value
        """
        self.value += amount
        return self.value
        
    def __str__(self) -> str:
        """String representation of the instance."""
        return f"ExampleClass(name='{self.name}', value={self.value})"


def fibonacci(n: int) -> List[int]:
    """Generate Fibonacci sequence up to n terms.
    
    Args:
        n (int): Number of terms to generate
        
    Returns:
        List of Fibonacci numbers
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("n must be non-negative")
        
    if n == 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
        
    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[i-1] + sequence[i-2])
        
    return sequence


def process_data(data: List[Dict]) -> Dict[str, any]:
    """Process a list of data dictionaries.
    
    Args:
        data (List[Dict]): List of data dictionaries
        
    Returns:
        Dictionary with processed statistics
    """
    if not data:
        return {"count": 0, "total": 0, "average": 0}
        
    total = sum(item.get("value", 0) for item in data)
    count = len(data)
    average = total / count if count > 0 else 0
    
    return {
        "count": count,
        "total": total,
        "average": average,
        "min": min(item.get("value", 0) for item in data),
        "max": max(item.get("value", 0) for item in data)
    }


def main():
    """Main function demonstrating the example features."""
    print("Code Editor IDE Example")
    print("=" * 30)
    
    # Create some example instances
    obj1 = ExampleClass("First", 10)
    obj2 = ExampleClass("Second", 20)
    
    # Demonstrate class methods
    print(f"Object 1: {obj1}")
    print(f"Object 2: {obj2}")
    
    obj1.increment(5)
    print(f"After increment: {obj1}")
    
    # Generate Fibonacci sequence
    fib_sequence = fibonacci(10)
    print(f"Fibonacci sequence (10 terms): {fib_sequence}")
    
    # Process some sample data
    sample_data = [
        {"name": "A", "value": 10},
        {"name": "B", "value": 20},
        {"name": "C", "value": 30},
        {"name": "D", "value": 40}
    ]
    
    stats = process_data(sample_data)
    print(f"Data statistics: {stats}")
    
    # Demonstrate error handling
    try:
        fibonacci(-1)
    except ValueError as e:
        print(f"Caught error: {e}")
    
    print("\nExample completed successfully!")


if __name__ == "__main__":
    main() 