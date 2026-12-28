#include <QCoreApplication>
#include "task.h"
#include "taskmanager.h"

void onTaskCompleted(const QString& description) {
    qInfo() << "[slot] task completed: " << description;
}
int main(int argc, char *argv[])
{
    QCoreApplication a(argc, argv);

    TaskManager *taskman = new TaskManager(&a);

    Task* task1 = new Task("buy groceries", &a);
    Task* task2 = new Task("fix bug1", &a);
    Task* task3 = new Task("buy car", &a);
    Task* task4 = new Task("buy gas", &a);

    //Task::connect(task1,&Task::taskCompleted,onTaskCompleted);
    taskman->addTask(task3);
    taskman->completeAllTasks();

    return a.exec();
}
