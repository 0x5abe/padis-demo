#!/bin/bash

git checkout main
git checkout -b uncomplete

sed -i.bak '/const uncompleteTask =/,+6d' src/todoapp.js
echo "const uncompleteTask = (name) => {
  const task = tasks.find((task) => task.name === name);
  task.done = false;
};

const addTimer = (name, time) => {
    // TODO
};" >> src/todoapp.js

rm src/todoapp.js.bak

git add .
git commit -m "uncomplete"

git push origin uncomplete

git checkout main

git checkout -b addTimer

sed -i.bak '/const addTimer =/,+2d' src/todoapp.js
echo "const addTimer = (name, time) => {
  const task = tasks.find((task) => task.name === name);
  task.timer = time;
};" >> src/todoapp.js

rm src/todoapp.js.bak

git add src/todoapp.js
git commit -m "addTimer"

git push origin addTimer

git checkout main

git merge uncomplete
git merge --strategy-option theirs addTimer

git push origin main