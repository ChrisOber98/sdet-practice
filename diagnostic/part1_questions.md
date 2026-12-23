# Part 1: Knowledge check

No AI, no Google. "don't know" is a valid answer.

---

## Python

**1.** List vs tuple: what's the difference, and when would you choose each?

> They both are ways to collect data into one object in python, i think the difference is a list is mutable and a tuple is immutable

**2.** Without running it, what does this print, and why?
```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)
```

> i honestly dont know

**3.** What is a decorator? Write one from memory that prints how long the wrapped function took.

```python
i dont know
```

**4.** What does `yield` do? When would a generator be better than returning a list?

> yield is used to return execution from a generator.  I honesly dont know when or why you would choose to use a generator over returning a list

**5.** What does a `with` statement do? How would you write your own object that works with `with`?

> not sure i think its used with context managers though

**6.** What are `*args` and `**kwargs`? Where might a test framework use them?

> they are ways to pass in a variable number of arguements i think args comes as a list and kwargs as a dict ?

**7.** What is `__init__.py` for? When you write `import foo.bar`, how does Python find it?

> __init__.py is a constrcutor that setups up an object when it is created.  Im not sure how python finds it

## Testing

**8.** What is a pytest fixture for? What does `scope=` change? What happens to code after a `yield` inside a fixture?

> a fixture is a function that sets up data and is resuable as something you can pass in as arguments pytest tests that return that data

**9.** Explain unit, integration and end-to-end tests. For *your* framework at work, give one example of each.

> unit test is small modular tests for functions and such, for example testing different edge cases for a new function you wrote.  Integation tests is more for how systems link to each other I think of this as maybe testing modules that rely on multiple modules within in it or something.  and end to end is the entire system

**10.** A device function accepts a dose from **0.5 to 10.0 mL inclusive**, in 0.1 steps. Which input values would you test, and why those?

> .4 and 10.01 for edge cases outside those values.  I would test a string input like "test" to test what hapens when a different type goes in.  and I would also test happy path so maybe like .7 as well.

**11.** Give 3 common causes of flaky tests.

> Idk i just know a flaky test is unrelaible and only passes on some occasions

## Git

**12.** `git merge` vs `git rebase`: what's the difference? Walk me through what you do when you hit a merge conflict.

> no clue

## CI / Debugging

**13.** A test passes on your machine but fails in Jenkins. List what you'd check, in order.

> no clue jenkins confuses me so much

**14.** Have you used a debugger (`breakpoint()`/pdb or your IDE's)? Describe how. When reading a Python traceback, which part do you look at first?

> i use the built in python debugger with launch.json biut i always have cursor set it up for me lol

## HTTP / APIs

**15.** 401 vs 403? PUT vs PATCH? What does "idempotent" mean?

> dont know

## SQL

**16.** Given these tables:
```
test_runs(id, name, started_at)
test_results(id, run_id, test_name, status)   -- status: 'passed' | 'failed' | 'skipped'
```
Write a query that returns each run's name and its number of failed tests, only for runs with more than 5 failures, most failures first.

```sql
i dont know sql and have never used it at my job
```

## Terminal / Docker

**17.** From the terminal, how would you find every `.py` file under the current folder that contains `TODO`? What is the difference between a Docker image and a container?

> dont know

## Your framework (the most important question)

**18.** Without looking at the code, describe how a test case written by a test engineer goes from a file → gets discovered → executed → result reported. Name the main modules or classes if you can. If you can only describe part of it, say which part you can't.

> we start by setting up the log directories for our logging, it then parses out test.json folder for the selected tests that the user configured and wants to run.  It creates a list of those file paths.  It then parses the config.json and makes sure based on ur config u are able to run the tests u selected.  It then set up our dev board. if everything is sucessful ot creates a test suite and starts running through each test case.  after each test case it logs to a master and test case log and after all test cases are done uploads to alm.  I think this is it but honestly i could be wrong lol

**19.** What part of the framework would you be most scared to change, and why?

> are hardware specific wrappers / jenkins / alm population ?

