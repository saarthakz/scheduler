from threading import Lock, Condition, Thread
from queue import Queue
from enum import Enum
from typing import Optional, Tuple
from abc import ABC, abstractmethod

class TaskType(Enum):
    ADD = 1
    SUBTRACT = 2
    MULTIPLY = 3
    DIVIDE = 4


class Task:
    def __init__(self, type: TaskType, operands: Tuple[int, int]) -> None:
        self.type = type
        self.operands = operands


class Operator(ABC):
    name: str
    queue: Optional[Queue[Task]] = None
    thread: Thread

    def __init__(self, name: str) -> None:
        self.name = name
        self.thread = Thread(target=self.action)

    def subscribe(self, queue: Queue):
        self.queue = queue

    def unsubscribe(self):
        self.queue = None
        
    def start(self):
        self.thread.start()

    @abstractmethod
    def action(self):
        pass


class Worker(Operator):
    def __init__(self, name: str) -> None:
        super().__init__(name)

    def process_task(self):
        if not self.queue:
            return

        task = self.queue.get()
        first, second = task.operands

        match task.type:
            case TaskType.ADD:
                res = first + second
            case TaskType.SUBTRACT:
                res = first - second
            case TaskType.MULTIPLY:
                res = first * second
            case TaskType.DIVIDE:
                res = first // second

        print(res)


class Client(Operator):
    def __init__(self, name: str) -> None:
        super().__init__(name)

    def schedule_task(self, task: Task):
        if not self.queue:
            return

        self.queue.put(task)
