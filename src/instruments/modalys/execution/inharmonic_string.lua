new()
set_sample_rate(44100)
set_number_of_channels(1)

-- String and bow

local inharmonic_string = create_object{
    kind = "bi-string",
    length = 8,
    tension = 2500,
    young = 100*10^12,
    name = "inharmonic_string"
}

local bow = create_object{
    kind = "bi-two-mass",
    name = "bow",
    smallmass = 0.0005,
    largemass = 0.05,
    stiffness0 = 100000,   -- h resonance ≈ 5 kHz
    stiffness1 = 20000,
    freqloss0 = 1000,
    freqloss1 = 1000,
    constloss0 = 50,
    constloss1 = 50
}

-- Accesses

local access_1h = create_access{
    where = inharmonic_string,
    position = 0.23,
    kind = "trans0",
    name = "access_1h"
}

local access_1v = create_access{
    where = inharmonic_string,
    position = 0.23,
    kind = "trans1",
    name = "access_1v"
}

local access_2h = create_access{
    where = bow,
    position = 1,
    kind = "trans0",
    name = "access_2h"
}

local access_2v = create_access{
    where = bow,
    position = 1,
    kind = "trans1",
    name = "access_2v"
}

-- bow connection and accesses

local bowing = create_connection{
    kind = "bow",

    bowvaccess = access_2v,
    bowhaccess = access_2h,

    objectvaccess = access_1v,
    objecthaccess = access_1h,

    bowinitialvposition = 0.01,
    objectinitialvposition = 0,

    rosin = {2, 10, 5, 4}
}

local bow_motion_h = create_access{
    where = bow,
    position = 0,
    kind = "trans0"
}

local bow_motion_v = create_access{
    where = bow,
    position = 0,
    kind = "trans1"
}

-- controllers

local speed_controller = create_controller{
    kind = "dynamic",
    value = 3.0
}

local speed = create_connection{
    kind = "speed",
    where = bow_motion_h,
    input = speed_controller
}

local force_controller = create_controller{
    kind = "dynamic",
    value = -15
}

local force = create_connection{
    kind = "force",
    where = bow_motion_v,
    input = force_controller
}

local zero = create_controller{ kind = "constant", value = 0 }

-- fingers

local function create_finger(position, index)
    local finger = create_object{kind = "bi-two-mass", name = "finger" .. index}

    local finger_v = create_access{where = finger, position = 1, kind = "trans1"}
    local finger_h = create_access{where = finger, position = 1, kind = "trans0"}

    local str_stop_v = create_access{where = inharmonic_string, position = position, kind = "trans1", name = "str_stop_v" .. index}
    local str_stop_h = create_access{where = inharmonic_string, position = position, kind = "trans0", name = "str_stop_h" .. index}

    local stop = create_connection{
        kind = "bi-fingerboard",
        fingervaccess = finger_v,
        fingerhaccess = finger_h,
        initialfingerposition = 0.02,
        stringvaccess = str_stop_v,
        stringhaccess = str_stop_h,
        initialstringposition = 0.01,
        fingerboardposition = 0,
        name = "fingerboard" .. index
    }

    local finger_drive_v = create_access{
    where = finger,
    position = 0,          -- large mass
    kind = "trans1",
    name = "finger_drive_v" .. index
    }

    local finger_drive_h = create_access{
        where = finger,
        position = 0,
        kind = "trans0",
        name = "finger_drive_h" .. index
    }

    local finger_pos_ctl = create_controller{ kind = "dynamic", value = 0 }

    local finger_position = create_connection{
        kind = "position",
        where = finger_drive_v,
        input = finger_pos_ctl,
        name = "finger_position" .. index
    }

    local finger_hold = create_connection{
        kind = "position",
        where = finger_drive_h,
        input = zero,
        name = "finger_hold" .. index
    }
    return {finger=finger, finger_drive_h=finger_drive_h, finger_drive_v=finger_drive_v, 
        str_stop_h=str_stop_h, str_stop_v=str_stop_v, stop=stop, finger_pos_ctl=finger_pos_ctl, 
        finger_position=finger_position, finger_hold=finger_hold}
end

local positions = {0.4, 0.6, 0.7, 0.8}

local finger_pos_ctls = {}

for i, position in ipairs(positions) do
    finger_pos_ctls[i] = create_finger(position, i)["finger_pos_ctl"]
end

local output = create_point_output{
    where = access_1h,
    channel = 1,
    gain = 1
}

apply_envelope(finger_pos_ctls[3], {
    0,      0.00,
    3.0,    0.00,
    3.1,    -0.1,
    5.0,    -0.1,
    5.1,    0.00
})

apply_envelope(finger_pos_ctls[2], {
    0,      0.00,
    5.5,    0.00,
    5.7,    -0.1,
    6.5,    -0.1,
    6.9,    0.00
})

run(10)
