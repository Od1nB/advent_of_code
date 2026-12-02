const std = @import("std");

const Color = enum(u3) { r, o, y, g, b, v };

fn parse(allocator: std.mem.Allocator, text: []const u8) ![]Color {
    const out = try allocator.alloc(Color, text.len);
    for (text, out) |c, *color| {
        color.* = std.meta.stringToEnum(Color, &.{c}) orelse return error.InvalidColor;
    }
    return out;
}

fn stepsTo(curr: Color, target: Color) u32 {
    const n: u32 = std.enums.values(Color).len;
    const steps = (@as(u32, @backingInt(target)) + n - @backingInt(curr)) % n;
    return if (steps == 0) n else steps;
}

fn calcDist(prog: []const Color) u32 {
    var total: u32 = 0;
    var curr: Color = .r;
    for (prog) |c| {
        total += stepsTo(curr, c);
        curr = c;
    }
    return total;
}

const route_rank = std.EnumArray(Color, u8).init(.{
    .r = 0,
    .v = 1,
    .b = 2,
    .g = 3,
    .y = 4,
    .o = 5,
});
fn byRoute(_: void, a: Color, b: Color) bool {
    return route_rank.get(a) < route_rank.get(b);
}

pub fn main(init: std.process.Init) !void {
    const arena = init.arena.allocator();
    const io = init.io;

    const args = try init.minimal.args.toSlice(arena);
    const fname = if (args.len > 1) args[1] else "../input.txt";

    const data = try std.Io.Dir.cwd().readFileAlloc(io, fname, arena, .unlimited);
    const program = try parse(arena, std.mem.trim(u8, data, " \t\r\n"));

    std.debug.print("task 1: {d}\n", .{calcDist(program)});

    std.mem.sort(Color, program, {}, byRoute);
    std.debug.print("task 2: {d}\n", .{calcDist(program)});
}
