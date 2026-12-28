	.file	"main.c"
	.text
	.globl	initial_value
	.bss
	.align 4
	.type	initial_value, @object
	.size	initial_value, 4
initial_value:
	.zero	4
	.globl	result
	.data
	.align 4
	.type	result, @object
	.size	result, 4
result:
	.long	9
	.text
	.globl	main
	.type	main, @function
main:
.LFB0:
	.cfi_startproc
	endbr64
	pushq	%rbp
	.cfi_def_cfa_offset 16
	.cfi_offset 6, -16
	movq	%rsp, %rbp
	.cfi_def_cfa_register 6
	movl	initial_value(%rip), %eax
	movl	$10, %esi
	movl	%eax, %edi
	call	add@PLT
	movl	%eax, result(%rip)
.L2:
	nop
	jmp	.L2
	.cfi_endproc
.LFE0:
	.size	main, .-main
	.ident	"GCC: (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0"
	.section	.note.GNU-stack,"",@progbits
	.section	.note.gnu.property,"a"
	.align 8
	.long	1f - 0f
	.long	4f - 1f
	.long	5
0:
	.string	"GNU"
1:
	.align 8
	.long	0xc0000002
	.long	3f - 2f
2:
	.long	0x3
3:
	.align 8
4:
