from airflow.decorators import dag, task
from airflow.models.baseoperator import chain
from airflow.models import Variable


@dag(
  'branching-dag',
  start_date=None,
  schedule=None,
  catchup=False,
  tags=["sample","ds3022"],
)

def branching_example():

  @task
  def upstream():
    variable_value = Variable.get("number", default_var="0")
    decision_input = float(variable_value)
    return decision_input

  @task.branch
  def choose_branch(decision_input: float):
    if decision_input > 0.5:
      return ["task_a", "task_b"]
    return ["task_c"]

  @task
  def task_a():
    print("Running task A")

  @task
  def task_b():
    print("Running task B")

  @task
  def task_c():
    print("Running task C")

  @task(trigger_rule="none_failed")
  def downstream():
    print("Running downstream")

  _upstream = upstream()
  _choose_branch = choose_branch(decision_input=_upstream)
  chain(_choose_branch, [task_a(), task_b(), task_c()], downstream())

branching_example()