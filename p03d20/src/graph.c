#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef enum {
    TOK_NUMBER,
    TOK_VARIABLE,
    TOK_OPERATOR,
    TOK_FUNCTION,
    TOK_LPAREN,
    TOK_RPAREN
} TokenType;

typedef enum {
    OP_ADD,
    OP_SUB,
    OP_MUL,
    OP_DIV,
    OP_NEG
} OperatorType;

typedef enum {
    FN_SIN,
    FN_COS,
    FN_TAN,
    FN_CTG,
    FN_SQRT,
    FN_LN
} FunctionType;

typedef struct {
    TokenType type;
    OperatorType op;
    FunctionType fn;
    double value;
} Token;

static Token *append_token(Token *list, size_t *count, size_t *capacity, Token token) {
    if (*count >= *capacity) {
        *capacity = *capacity ? *capacity * 2 : 16;
        list = realloc(list, (*capacity) * sizeof(Token));
        if (!list) {
            fprintf(stderr, "n/a\n");
            exit(EXIT_FAILURE);
        }
    }
    list[(*count)++] = token;
    return list;
}

static int is_letter(char c) {
    return (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z');
}

static int is_digit(char c) {
    return c >= '0' && c <= '9';
}

static int token_precedence(const Token *t) {
    if (t->type != TOK_OPERATOR) {
        return 0;
    }
    switch (t->op) {
    case OP_NEG:
        return 4;
    case OP_MUL:
    case OP_DIV:
        return 3;
    case OP_ADD:
    case OP_SUB:
        return 2;
    }
    return 0;
}

static int token_is_left_assoc(const Token *t) {
    if (t->type != TOK_OPERATOR) {
        return 0;
    }
    return t->op != OP_NEG;
}

static int parse_function(const char *text, size_t len, FunctionType *out) {
    if (len == 1 && text[0] == 'x') {
        return -1;
    }
    if (len == 3 && !strncmp(text, "sin", 3)) {
        *out = FN_SIN;
        return 0;
    }
    if (len == 3 && !strncmp(text, "cos", 3)) {
        *out = FN_COS;
        return 0;
    }
    if (len == 3 && !strncmp(text, "tan", 3)) {
        *out = FN_TAN;
        return 0;
    }
    if (len == 3 && !strncmp(text, "ctg", 3)) {
        *out = FN_CTG;
        return 0;
    }
    if (len == 4 && !strncmp(text, "sqrt", 4)) {
        *out = FN_SQRT;
        return 0;
    }
    if (len == 2 && !strncmp(text, "ln", 2)) {
        *out = FN_LN;
        return 0;
    }
    return -1;
}

static int tokenize(const char *expr, Token **out_tokens, size_t *out_count) {
    size_t len = strlen(expr);
    size_t idx = 0;
    size_t count = 0;
    size_t cap = 0;
    Token *tokens = NULL;
    int allow_unary = 1;

    while (idx < len) {
        char c = expr[idx];
        if (c == ' ' || c == '\t' || c == '\r' || c == '\n') {
            idx++;
            continue;
        }
        if (c == '(') {
            Token t = {TOK_LPAREN, 0, 0, 0.0};
            tokens = append_token(tokens, &count, &cap, t);
            idx++;
            allow_unary = 1;
            continue;
        }
        if (c == ')') {
            Token t = {TOK_RPAREN, 0, 0, 0.0};
            tokens = append_token(tokens, &count, &cap, t);
            idx++;
            allow_unary = 0;
            continue;
        }
        if (c == '+' || c == '-') {
            if (allow_unary) {
                if (c == '+') {
                    idx++;
                    continue;
                }
                Token t = {TOK_OPERATOR, OP_NEG, 0, 0.0};
                tokens = append_token(tokens, &count, &cap, t);
                idx++;
                allow_unary = 1;
                continue;
            }
            OperatorType op = c == '+' ? OP_ADD : OP_SUB;
            Token t = {TOK_OPERATOR, op, 0, 0.0};
            tokens = append_token(tokens, &count, &cap, t);
            idx++;
            allow_unary = 1;
            continue;
        }
        if (c == '*' || c == '/') {
            OperatorType op = c == '*' ? OP_MUL : OP_DIV;
            Token t = {TOK_OPERATOR, op, 0, 0.0};
            tokens = append_token(tokens, &count, &cap, t);
            idx++;
            allow_unary = 1;
            continue;
        }
        if (is_digit(c) || c == '.') {
            size_t start = idx;
            int seen_dot = 0;
            if (c == '.') {
                seen_dot = 1;
                idx++;
                if (idx >= len || !is_digit(expr[idx])) {
                    free(tokens);
                    return 0;
                }
            }
            while (idx < len && is_digit(expr[idx])) {
                idx++;
            }
            if (idx < len && expr[idx] == '.') {
                if (seen_dot) {
                    free(tokens);
                    return 0;
                }
                seen_dot = 1;
                idx++;
                if (idx < len && !is_digit(expr[idx])) {
                    free(tokens);
                    return 0;
                }
                while (idx < len && is_digit(expr[idx])) {
                    idx++;
                }
            }
            char buffer[64];
            size_t num_len = idx - start;
            if (num_len >= sizeof(buffer)) {
                free(tokens);
                return 0;
            }
            memcpy(buffer, expr + start, num_len);
            buffer[num_len] = '\0';
            char *endptr = NULL;
            double value = strtod(buffer, &endptr);
            if (!endptr || *endptr != '\0') {
                free(tokens);
                return 0;
            }
            Token t = {TOK_NUMBER, 0, 0, value};
            tokens = append_token(tokens, &count, &cap, t);
            allow_unary = 0;
            continue;
        }
        if (is_letter(c)) {
            size_t start = idx;
            while (idx < len && is_letter(expr[idx])) {
                idx++;
            }
            size_t name_len = idx - start;
            if (name_len == 1 && expr[start] == 'x') {
                Token t = {TOK_VARIABLE, 0, 0, 0.0};
                tokens = append_token(tokens, &count, &cap, t);
                allow_unary = 0;
                continue;
            }
            FunctionType fn;
            if (parse_function(expr + start, name_len, &fn) != 0) {
                free(tokens);
                return 0;
            }
            Token t = {TOK_FUNCTION, 0, fn, 0.0};
            tokens = append_token(tokens, &count, &cap, t);
            allow_unary = 1;
            continue;
        }
        free(tokens);
        return 0;
    }
    if (count == 0) {
        free(tokens);
        return 0;
    }
    *out_tokens = tokens;
    *out_count = count;
    return 1;
}

static int infix_to_rpn(const Token *tokens, size_t count, Token **out_rpn, size_t *out_count) {
    Token *output = NULL;
    size_t out_len = 0, out_cap = 0;
    Token *stack = NULL;
    size_t stack_len = 0, stack_cap = 0;

    for (size_t i = 0; i < count; ++i) {
        const Token *t = &tokens[i];
        if (t->type == TOK_NUMBER || t->type == TOK_VARIABLE) {
            output = append_token(output, &out_len, &out_cap, *t);
            continue;
        }
        if (t->type == TOK_FUNCTION) {
            stack = append_token(stack, &stack_len, &stack_cap, *t);
            continue;
        }
        if (t->type == TOK_OPERATOR) {
            while (stack_len > 0) {
                Token *top = &stack[stack_len - 1];
                if ((top->type == TOK_OPERATOR &&
                     ((token_is_left_assoc(t) && token_precedence(top) >= token_precedence(t)) ||
                      (!token_is_left_assoc(t) && token_precedence(top) > token_precedence(t)))) ||
                    top->type == TOK_FUNCTION) {
                    output = append_token(output, &out_len, &out_cap, *top);
                    stack_len--;
                    continue;
                }
                break;
            }
            stack = append_token(stack, &stack_len, &stack_cap, *t);
            continue;
        }
        if (t->type == TOK_LPAREN) {
            stack = append_token(stack, &stack_len, &stack_cap, *t);
            continue;
        }
        if (t->type == TOK_RPAREN) {
            int found_left = 0;
            while (stack_len > 0) {
                Token top = stack[--stack_len];
                if (top.type == TOK_LPAREN) {
                    found_left = 1;
                    break;
                }
                output = append_token(output, &out_len, &out_cap, top);
            }
            if (!found_left) {
                free(output);
                free(stack);
                return 0;
            }
            if (stack_len > 0 && stack[stack_len - 1].type == TOK_FUNCTION) {
                output = append_token(output, &out_len, &out_cap, stack[--stack_len]);
            }
            continue;
        }
    }

    while (stack_len > 0) {
        Token top = stack[--stack_len];
        if (top.type == TOK_LPAREN || top.type == TOK_RPAREN) {
            free(output);
            free(stack);
            return 0;
        }
        output = append_token(output, &out_len, &out_cap, top);
    }
    free(stack);
    if (out_len == 0) {
        free(output);
        return 0;
    }
    *out_rpn = output;
    *out_count = out_len;
    return 1;
}

static int evaluate_rpn(const Token *rpn, size_t count, double x_value, double *result) {
    double *stack = NULL;
    size_t len = 0, cap = 0;

    for (size_t i = 0; i < count; ++i) {
        const Token *t = &rpn[i];
        if (t->type == TOK_NUMBER) {
            if (len >= cap) {
                cap = cap ? cap * 2 : 16;
                stack = realloc(stack, cap * sizeof(double));
                if (!stack) return 0;
            }
            stack[len++] = t->value;
            continue;
        }
        if (t->type == TOK_VARIABLE) {
            if (len >= cap) {
                cap = cap ? cap * 2 : 16;
                stack = realloc(stack, cap * sizeof(double));
                if (!stack) return 0;
            }
            stack[len++] = x_value;
            continue;
        }
        if (t->type == TOK_OPERATOR) {
            if (t->op == OP_NEG) {
                if (len < 1) {
                    free(stack);
                    return 0;
                }
                stack[len - 1] = -stack[len - 1];
                continue;
            }
            if (len < 2) {
                free(stack);
                return 0;
            }
            double rhs = stack[--len];
            double lhs = stack[--len];
            double value;
            if (t->op == OP_ADD) {
                value = lhs + rhs;
            } else if (t->op == OP_SUB) {
                value = lhs - rhs;
            } else if (t->op == OP_MUL) {
                value = lhs * rhs;
            } else if (t->op == OP_DIV) {
                if (rhs == 0.0) {
                    free(stack);
                    return 0;
                }
                value = lhs / rhs;
            } else {
                free(stack);
                return 0;
            }
            stack[len++] = value;
            continue;
        }
        if (t->type == TOK_FUNCTION) {
            if (len < 1) {
                free(stack);
                return 0;
            }
            double arg = stack[--len];
            double value;
            switch (t->fn) {
            case FN_SIN:
                value = sin(arg);
                break;
            case FN_COS:
                value = cos(arg);
                break;
            case FN_TAN:
                value = tan(arg);
                break;
            case FN_CTG: {
                double s = sin(arg);
                if (s == 0.0) {
                    free(stack);
                    return 0;
                }
                value = cos(arg) / s;
                break;
            }
            case FN_SQRT:
                if (arg < 0.0) {
                    free(stack);
                    return 0;
                }
                value = sqrt(arg);
                break;
            case FN_LN:
                if (arg <= 0.0) {
                    free(stack);
                    return 0;
                }
                value = log(arg);
                break;
            default:
                free(stack);
                return 0;
            }
            if (!isfinite(value)) {
                free(stack);
                return 0;
            }
            stack[len++] = value;
            continue;
        }
        free(stack);
        return 0;
    }
    if (len != 1) {
        free(stack);
        return 0;
    }
    *result = stack[0];
    free(stack);
    return 1;
}

int main(void) {
    char buffer[1024];
    if (!fgets(buffer, sizeof(buffer), stdin)) {
        printf("n/a");
        return 0;
    }
    size_t len = strlen(buffer);
    while (len > 0 && (buffer[len - 1] == '\n' || buffer[len - 1] == '\r')) {
        buffer[--len] = '\0';
    }
    if (len == 0) {
        printf("n/a");
        return 0;
    }

    Token *tokens = NULL;
    size_t token_count = 0;
    if (!tokenize(buffer, &tokens, &token_count)) {
        printf("n/a");
        return 0;
    }

    Token *rpn = NULL;
    size_t rpn_count = 0;
    if (!infix_to_rpn(tokens, token_count, &rpn, &rpn_count)) {
        free(tokens);
        printf("n/a");
        return 0;
    }
    free(tokens);

    const int rows = 25;
    const int cols = 80;
    char grid[25][80];
    for (int i = 0; i < rows; ++i) {
        for (int j = 0; j < cols; ++j) {
            grid[i][j] = '.';
        }
    }

    const double x_min = 0.0;
    const double x_max = 4.0 * M_PI;
    const double x_step = (cols > 1) ? (x_max - x_min) / (cols - 1) : 0.0;
    const int origin_row = 12;
    const double vertical_scale = 12.0;

    for (int col = 0; col < cols; ++col) {
        double x_value = x_min + x_step * col;
        double y_value;
        if (!evaluate_rpn(rpn, rpn_count, x_value, &y_value)) {
            free(rpn);
            printf("n/a");
            return 0;
        }
        if (!isfinite(y_value)) {
            free(rpn);
            printf("n/a");
            return 0;
        }
        if (y_value > 1e6 || y_value < -1e6) {
            // results extremely large; consider invalid for plotting
            free(rpn);
            printf("n/a");
            return 0;
        }
        double row_real = origin_row + y_value * vertical_scale;
        int row = (int)floor(row_real + 0.5);
        if (row >= 0 && row < rows) {
            grid[row][col] = '*';
        }
    }
    free(rpn);

    for (int i = 0; i < rows; ++i) {
        fwrite(grid[i], 1, cols, stdout);
        if (i < rows - 1) {
            putchar('\n');
        }
    }
    return 0;
}
