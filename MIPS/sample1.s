	
	.data
		
		age:		.word 0
		height:		.word 0
		ageplusheight:  .word 0
		name:		.space 50 #50 *1byte(char)
		
		sentence1:	.asciiz "What's your name?\n"
		sentence2:	.asciiz "Hello "
		sentence3:	.asciiz "\n How old are you?\n"
		sentence4:	.asciiz "\n Enter your height in inches: "
		sentence5:	.asciiz "\n Your age + height ="
		
	.text
		main:   
			li $v0, 4
			la $a0, sentence1
			syscall
			
			li $v0, 8	# thực thi  cpu sẽ đọc từ bàn phím trước và khi tđó $a sẽ thay dổi chế độ  phù hợp 
			li $a1, 50
			la $a0, name 
			syscall 
			
			li $v0, 4
			la $a0, sentence2
			syscall
			
			li $v0, 4
			la $a0,name
			syscall
 			
 			li $v0, 4
			la $a0, sentence3
			syscall
			
			
			li $v0, 5
			syscall
			
			move $t0 ,$v0
			
		
			#li $v0, 1
			#lw $a0, age
			#syscall
			
			li $v0, 4
			la $a0, sentence4
			syscall
			
			li $v0, 5
			syscall
			
			move $t1, $v0
			
			add $t2,$t1,$t0
			
			
			
			li $v0, 4
			la $a0, sentence5
			syscall
			
			
			li $v0,1
			move $a0, $t2
			syscall
			
			