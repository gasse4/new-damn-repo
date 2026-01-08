// vulnerable.c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

// ❌ VULNERABLE: Buffer overflow with strcpy
void copy_string(char *dest, const char *src) {
    strcpy(dest, src);
}

// ❌ VULNERABLE: gets() is always dangerous
void read_input(char *buffer) {
    gets(buffer);
}

// ❌ VULNERABLE: sprintf buffer overflow
void format_string(char *buffer, const char *name) {
    sprintf(buffer, "Hello, %s!", name);
}

// ❌ VULNERABLE: Command injection via system()
void run_command(const char *cmd) {
    system(cmd);
}

// ❌ VULNERABLE: Command injection via exec family
void execute(const char *program) {
    execl(program, program, NULL);
}

// ❌ VULNERABLE: Format string vulnerability
void print_message(const char *msg) {
    printf(msg);
}

// ❌ VULNERABLE: malloc(0) is undefined
void *allocate_zero() {
    return malloc(0);
}

int main() {
    printf("Vulnerable C code for testing\n");
    return 0;
}
