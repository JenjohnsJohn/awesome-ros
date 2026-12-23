# awesome-ros

**Developer preview · MIT**

## Purpose

Validate synthetic ROS 2 topic messages against a declared field schema. This original, compact exercise turns the curated reading path into a reproducible invariant.

## Official reading path

- [ROS 2 topics](https://docs.ros.org/en/rolling/Concepts/Basic/About-Topics.html)
- [ROS 2 interfaces](https://docs.ros.org/en/rolling/Concepts/Basic/About-Interfaces.html)

## Reproduce

Prerequisite: Python 3.12 or later.

```sh
python -m unittest -v
```

The tests use synthetic inputs, require no credentials and make no network calls.

## Example

Run the test command, change one synthetic input in `test_app.py`, and rerun it to observe the documented invariant and rejection behavior.

## Limitations

This exercise does not start ROS, discover nodes, serialize DDS messages, enforce QoS, or communicate with robots.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

