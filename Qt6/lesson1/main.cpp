#include <QCoreApplication>
#include <qtextstream.h>
#include <QDebug>
#include <QString>
#include <QTimer>
int main(int argc, char *argv[])
{
    QCoreApplication a(argc, argv);
    QTimer::singleShot(5000,&a, &QCoreApplication::quit);
    QTextStream inputstream(stdin);
    QTextStream outputstream(stdout);

    qInfo() << "Nhap hai so ở đây";

    QString name =inputstream.readLine();
    outputstream << "hello" << name;
    outputstream.flush();
    qInfo() << "he" << name;

    return a.exec();
}

