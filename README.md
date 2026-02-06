# Coding Challenge: Producer-Consumer Pattern

Complete the producer-consumer example provided in [src/challenge/](src/challenge/), following the **best practices** you consider relevant.

## Requirements

- We have a total of two entities: a single consumer and a single producer.
- Consumer and producer run concurrently.
- As soon as the producer produces something, the consumer consumes it.
- When the producer finishes, the consumer finishes as well.

## Constraints

- No external libraries can be used, only python's standard library
- You can read through python documentation or search for answers on Google/StackOverflow
- ChatGPT/other LLM tools can also be used

## Additional information
- Feel free to add unit or integration tests to [tests/test_main.py](./tests/test_main.py) file.
  - It is **NOT required**, but you can add them, if you want.
- If you see "code smells" in [src/challenge](src/challenge/) folder, feel free to fix them.
  - [utils.py](src/challenge/utils.py) - **do not modify behavior** of the functions!

## Deliverables
- Merge Request with the implementation.
