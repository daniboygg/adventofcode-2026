package main

import "core:fmt"
import "core:mem"
import "core:os"
import "core:strings"

main :: proc() {
	track: mem.Tracking_Allocator
	mem.tracking_allocator_init(&track, context.allocator)
	context.allocator = mem.tracking_allocator(&track)
	defer {
		for _, entry in track.allocation_map {
			fmt.eprintf("%v leaked %v bytes\n", entry.location, entry.size)
		}
		mem.tracking_allocator_destroy(&track)
	}

	data, err := os.read_entire_file("input.txt", context.allocator)
	if err != nil {
		fmt.eprintln("Cannot read input.txt:", err)
		os.exit(1)
	}
	defer delete(data)

	lines := make([dynamic]string)
	defer delete(lines)
	text := string(data)
	for line in strings.split_lines_iterator(&text) {
		if len(line) == 0 {
			continue
		}
		append(&lines, line)
	}

	fmt.println("Result 1:", first(lines[:]))
	fmt.println("Result 2:", second(lines[:]))
}

first :: proc(lines: []string) -> int {
	return 0
}

second :: proc(lines: []string) -> int {
	return 0
}
