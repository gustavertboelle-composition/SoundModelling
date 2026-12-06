-- find modules
package.path = package.path .. ";C:/Users/gusta/Documents/VSCode/Resynthesis/src/instruments/modalys/geometry/?.lua"
package.path = package.path .. ";C:/Users/gusta/Documents/VSCode/Resynthesis/src/instruments/modalys/libraries/?.lua"

local geometry = require("geometry")
require("tools")
local json = require("dkjson")

-- get environment variables
local metadata_path = os.getenv("MODALYS_METADATA")
local experiment_dir = os.getenv("MODALYS_EXPERIMENT_DIR")

if not metadata_path then
    error("No metadata file specified")
end

-- read metadata file from python orchestrator
local file, err = io.open(metadata_path, "r")

if not file then
    error("Could not open metadata file: " .. err)
end

local contents = file:read("*a")
file:close()

local metadata, position, err = json.decode(contents)

if err then
    error("Error decoding JSON: " .. err)
end

print("Starting simulation")

-- start

local geometry_function = geometry[metadata.function_name]
local parameters = metadata.parameters
local s_max = metadata.s_max
local t_max = metadata.t_max

if metadata.save == true then
    local mesh, parametric_function = geometry_function(parameters, s_max, t_max)
    modalys.save_mesh{
        mesh = mesh,
        path = experiment_dir .. "/" .. tostring(metadata.function_name) .. "_mesh.mesh"
    }
end

for i, point in ipairs(metadata.points) do

    new()
    set_sample_rate(44100)
    set_number_of_channels(1)

    -- create 3D mesh

    local geometry_function = geometry[metadata.function_name]
    local parameters = metadata.parameters

    local mesh, parametric_function = geometry_function(parameters, s_max, t_max)

    local object = modalys.create_object{
        kind = "finite-element",
        name = "three-lobe",

        mesh = mesh,

        modes = metadata.modes,

        density = 2700,
        young = 7e10,
        poisson = 0.33,

        thickness = 0.003,

        freqloss = 0.1,
        constloss = 0.5
    }

    local x, y, z = parametric_function(point[1], point[2])

    local impact_access = modalys.create_access{
        where = object,
        kind = "xyz",
        position = {x, y, z},
        name = "impact_access"
    }

    local mallet = create_object{
        kind = "mono-two-mass",
        name = "mallet",
        smallmass = 0.01,
        largemass = 0.05,
        stiffness = 100000,
        freqloss = 100,
        constloss = 0
    }

    local mallet_head = create_access{
        where = mallet,
        position = 1,
        kind = "trans0",
        name = "mallet_head"
    }

    local mallet_handle = create_access{
        where = mallet,
        position = 0,
        kind = "trans0",
        name = "mallet_handle"
    }

    local strike = create_connection{
        kind = "strike",
        where1 = mallet_head,
        where2 = impact_access,
        object1initialposition = 0.2,
        object2initialposition = 0
    }

    local contact_state = create_controller{
        kind = "connection-state",
        connection = strike
    }

    local speed = create_controller{
        kind = "lua",
        inputs = {contact_state},
        period = 0,
        script = [[
            function initialize()
            
                speed = -1
                hit = false

            end

            function update()

                if inlet(1) > 0 then
                    hit = true
                end

                if hit == true then
                    speed = 1
                end

                return speed
            end
        ]]
    }

    local swing_mallet = create_connection{
        kind = "speed",
        name = "swing_mallet",
        where = mallet_handle,
        input = speed
    }

    -- outputs

    local output_s = 0.25
    local output_t = 0.25

    local output_x, output_y, output_z = parametric_function(output_s, output_t)

    local output_access = create_access{
        kind = "xyz",
        where = object,
        position = {output_x, output_y, output_z}
    }

    local output = create_point_output{
        where = output_access,
        channel = 1,
        gain = 1
    }

    run(10)
    print("Completed simulation: ", i)

    if metadata.save == true then
       local output_path = string.format(
            "%s/strike_%04d.aiff",
            experiment_dir,
            i
        )
       save_sound(output_path)
    end

end