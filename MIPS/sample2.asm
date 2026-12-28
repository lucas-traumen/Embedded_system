.data
	price:		.float 0.0 
	golden:		.double 1.618
	ret:		.byte  0
	
	
	sentence1: 	.asciiz "Enter what the price of gas was last time you filled up: \n"
	sentence2: 	.asciiz " is too expensive\n"
	sentence3:	.asciiz "The golden ratio is roughly \n"
.text 
	main:	
		li $v0, 4
		la $a0,sentence1 
		syscall 
		
		li $v0, 6
		syscall 
		
		#move $t0, $f0
		
		
		li $v0, 2 
		mov.s  $f12,$f0	
		swc1   $f0, price
		syscall
		
		li $v0, 4
		la $a0,sentence2 
		syscall
		
		#li $v0, 2 
		#lwc1  $f12,price 
		#syscall
		
		li $v0, 4
		la $a0,sentence3
		syscall
		
		li $v0, 3 	
		ldc1  $f12, golden 
		syscall
		
		
		