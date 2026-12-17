CC ?= gcc
CFLAGS_COMMON := -Wall -Wextra -Werror -std=c17
CFLAGS_DEBUG := $(CFLAGS_COMMON) -O0 -g
CFLAGS_RELEASE := $(CFLAGS_COMMON) -O3 -DNDEBUG

OUT_DIR := /tmp/bench-tr
BIN_DEBUG := $(OUT_DIR)/bench_c_debug
BIN_RELEASE := $(OUT_DIR)/bench_c_release

.PHONY: all debug release clean

all: release

debug: $(BIN_DEBUG)

release: $(BIN_RELEASE)

$(OUT_DIR):
	mkdir -p $(OUT_DIR)

$(BIN_DEBUG): main.c | $(OUT_DIR)
	$(CC) $(CFLAGS_DEBUG) main.c -o $(BIN_DEBUG)

$(BIN_RELEASE): main.c | $(OUT_DIR)
	$(CC) $(CFLAGS_RELEASE) main.c -o $(BIN_RELEASE)

clean:
	rm -f $(BIN_DEBUG) $(BIN_RELEASE)
