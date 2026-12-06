require("tools")

local geometry = {}

function geometry.create_three_lobe(parameters, s_max, t_max)

    local parametric_function = function(s, t)
        local phi = 2 * math.pi * s
        local theta = 2 * math.pi * t

        local R1 = parameters[1]
        local R2 = parameters[2]
        local r = parameters[3]

        local radius = R1 + R2 * math.cos((3)*theta) + r * math.cos(phi)

        return radius * math.cos(theta),
            radius * math.sin(theta),
            r * math.sin(phi)

    end

    local surface = ParametricSurface3D:new{
        resolution_s = 30,
        resolution_t = 30,
        f = parametric_function,
        s_min = 0,
        s_max = s_max,
        t_min = 0,
        t_max = t_max
    }

    return surface:createMesh(), parametric_function

end

function geometry.create_sphere(parameters, s_max, t_max)

    local parametric_function = function(s, t)
        local phi = 2 * math.pi * s
        local theta = 2 * math.pi * t
        local radius = parameters[1]


        return radius * math.cos(theta) * math.cos(phi),
            radius * math.sin(theta) * math.cos(phi),
            radius * math.sin(phi)

    end

    local surface = ParametricSurface3D:new{
        resolution_s = 30,
        resolution_t = 30,
        f = parametric_function,
        s_min = 0,
        s_max = s_max,
        t_min = 0,
        t_max = t_max
    }

    return surface:createMesh(), parametric_function

end

function geometry.create_weird_curve_4_5(parameters, s_max, t_max)

    local parametric_function = function(s, t)
        local phi = 2 * math.pi * s
        local theta = 2 * math.pi * t

        local p1 = parameters[1]
        local p2 = parameters[2]
        local p3 = parameters[3]

        local radius = p1 + p2 * math.cos(4*phi) + p3 * math.cos(5*theta)

        return radius * math.cos(theta),
            radius * math.sin(theta),
            radius * math.cos(phi)

    end

    local surface = ParametricSurface3D:new{
        resolution_s = 30,
        resolution_t = 30,
        f = parametric_function,
        s_min = 0,
        s_max = s_max,
        t_min = 0,
        t_max = t_max
    }

    return surface:createMesh(), parametric_function

end

function geometry.create_weird_curve_5_7(parameters, s_max, t_max)

    local parametric_function = function(s, t)
        local phi = 2 * math.pi * s
        local theta = 2 * math.pi * t

        local p1 = parameters[1]
        local p2 = parameters[2]
        local p3 = parameters[3]

        local radius = p1 + p2 * math.cos(5*phi) + p3 * math.cos(7*theta)

        return radius * math.cos(theta),
            radius * math.sin(theta),
            radius * math.cos(phi)

    end

    local surface = ParametricSurface3D:new{
        resolution_s = 30,
        resolution_t = 30,
        f = parametric_function,
        s_min = 0,
        s_max = s_max,
        t_min = 0,
        t_max = t_max
    }

    return surface:createMesh(), parametric_function

end

return geometry