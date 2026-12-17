/* Marco mínimo de pruebas sin dependencias (de la FW-1884, tests/check.h; genérico de la plantilla: no editar aquí,
 * lo renueva actualizar_proyecto.sh).
 * Uso: CHECK(cond); CHECK_EQ(a, b); CHECK_STR(a, b); y al final de main(): return check_done();
 * Cada fallo se imprime con fichero y línea; check_done() resume y devuelve 1 si algo falló (lo usa tests/Makefile). */
#ifndef CHECK_H
#define CHECK_H

#include <stdio.h>
#include <string.h>

static int check_total, check_fallos;

#define CHECK(c) do { check_total++; if (!(c)) { check_fallos++; \
	fprintf(stderr, "%s:%d: falla CHECK(%s)\n", __FILE__, __LINE__, #c); } } while (0)

#define CHECK_EQ(a, b) do { long long check_a_ = (long long)(a), check_b_ = (long long)(b); check_total++; \
	if (check_a_ != check_b_) { check_fallos++; fprintf(stderr, "%s:%d: %s = %lld, se esperaba %s = %lld\n", \
	__FILE__, __LINE__, #a, check_a_, #b, check_b_); } } while (0)

#define CHECK_STR(a, b) do { const char *check_a_ = (a), *check_b_ = (b); check_total++; \
	if (!check_a_ || !check_b_ || strcmp(check_a_, check_b_) != 0) { check_fallos++; \
	fprintf(stderr, "%s:%d: %s = «%s», se esperaba «%s»\n", __FILE__, __LINE__, #a, \
	check_a_ ? check_a_ : "(null)", check_b_ ? check_b_ : "(null)"); } } while (0)

static int check_fin(const char *fichero) {
	printf("%s: %d comprobaciones, %d fallo(s)\n", fichero, check_total, check_fallos);
	return check_fallos != 0;
}
#define check_done() check_fin(__FILE__)

#endif
