# 🔢 Number to Words Converter

The objective of this project is to create a Python function that converts a given integer into its word representation. For example, the number `123` should be converted to the string "one hundred twenty-three". The solution involves breaking down the problem into manageable parts and using a recursive approach to construct the word representation of numbers.


## Detailed Breakdown

1. **Handling Numbers Less Than 20**: 
   - Check if the number is less than 20.
   - Return the corresponding word from the `UNDER_20` dictionary.

2. **Handling Numbers from 20 to 99**:
   - Check if the number is less than 100.
   - Find the word for the tens place from the `TENS` dictionary.
   - Find the word for the units place from the `UNDER_20` dictionary if the remainder is non-zero.
   - Concatenate the tens and unit words appropriately.

3. **Handling Numbers 100 and Above**:
   - Identify the largest pivot value from the `ABOVE_100` dictionary that is less than or equal to the number.
   - Divide the number by this pivot to find the multiplier for the significant number (e.g., "two" in "two hundred").
   - Recursively call `number2words` for both the multiplier and the remainder of the division.
   - Concatenate the results to form the full word representation.

This function is designed to handle numbers of any size, as long as they are within the range of standard English number words (up to the largest key in `ABOVE_100`). It uses recursion elegantly to handle the complexity of the English number system in a concise and readable manner.


## Usage

1. Command-line Interface

```bash
python main.py
```

2. Streamlit UI

```bash
streamlit run stream.py
```

## Enhancements
Future improvements could include:
- Adding support for negative numbers.
- Handling decimal numbers.
- Expanding the range of numbers supported.