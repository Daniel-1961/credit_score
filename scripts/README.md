# Scripts

Command-line entry points that run a full step of the project, e.g.:

- processing raw data into features
- training and saving a model

Scripts should stay thin: they import the real logic from `src/` and run it.
