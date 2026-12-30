-- For the pinesy harness, as PINESY_HARNESS_PROBE. It gives a game a fixed start:
-- MILL_MAP: the link map of the build. MILL_SEED: the random seed.
-- MILL_CASH: the money at the start. MILL_YEAR: the year.
local cpu = manager.machine.devices[":maincpu"]
local mem = cpu.spaces["program"]
local at = {}
for l in io.lines(os.getenv("MILL_MAP")) do
    local n, a = l:match("^_(%w+)%s+=%s+%$(%x+)")
    if n then at[n] = tonumber(a, 16) end
    n, a = l:match("^_([%w_]+)%s+=%s+%$(%x+)")
    if n then at[n] = tonumber(a, 16) end
end
local seed, cash, year = tonumber(os.getenv("MILL_SEED") or "1984"), tonumber(os.getenv("MILL_CASH") or ""), tonumber(os.getenv("MILL_YEAR") or "")
local done
mill_probe = emu.add_machine_frame_notifier(function()
    if mem:read_u8(at.scene_shown) == 0x81 then
        mem:write_u16(at.seed_fixed, seed)
        if not done then
            done = true
            if cash then mem:write_u32(at.g, cash) end
            if year then mem:write_u16(at.g + tonumber(os.getenv("MILL_YEAR_AT")), year) end
        end
    else
        done = false
    end
end)
