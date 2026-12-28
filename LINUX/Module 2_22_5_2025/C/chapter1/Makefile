

pre1: main.c app.c app.h
	gcc -E main.c -o main.i -I.
compile1: main.i
	gcc -S main.i -o main.s
assembly1: main.s
	gcc -c main.s -o main.o
pre2: app.c app.h
	gcc -E app.c -o app.i -I.
compile2: app.i
	gcc -S app.i -o app.s
assembly2: app.s
	gcc -c app.s -o app.o
linker: main.o app.o
	gcc main.o app.o -o program.elf
all:
	make pre1 pre2 compile1 compile2 assembly1 assembly2 linker
clean:
	rm -rf *.s *.o *.efl *.i program
