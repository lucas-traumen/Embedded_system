#include <stdio.h>
#include <malloc.h>


void Swappointer(int **a, int **b)
{
    int temp =**a;
    **a=**b;
    **b=temp;

}

int main (void)
{

    int *a= (int*)malloc(sizeof(int));
    int *b= (int*)malloc(sizeof(int));

     *a=100;
     *b=200;

    Swappointer(&a,&b);

    printf("%d %d \n",*a,*b);


    return 0;
}
