---@meta
-- Modalys Lua API declarations for Lua Language Server.
-- Runtime implementations are provided by Modalys.

---@class modalys
modalys = {}

---@param ... any
---@return any
modalys.create_controller = function(...) end
---@param ... any
---@return any
modalys.create_object = function(...) end
modalys.make_object = modalys.create_object
---@param ... any
---@return any
modalys.create_access = function(...) end
modalys.make_access = modalys.create_access
---@param ... any
---@return any
modalys.create_connection = function(...) end
modalys.make_connection = modalys.create_connection
---@param ... any
---@return any
modalys.create_input_force_signal_access = function(...) end
---@param ... any
---@return any
modalys.create_point_input = function(...) end
---@param ... any
---@return any
modalys.create_point_output = function(...) end
---@param ... any
---@return any
modalys.create_speed_connection = function(...) end
---@param ... any
---@return any
modalys.create_mesh = function(...) end
modalys.make_mesh = modalys.create_mesh
---@param ... any
---@return any
modalys.extend_mesh = function(...) end
---@param ... any
---@return any
modalys.coordinates_to_node = function(...) end
---@param ... any
---@return any
modalys.freeze_object = function(...) end
---@param ... any
---@return number
modalys.freq_to_midi = function(...) end
---@param ... any
---@return number
modalys.midi_to_freq = function(...) end
---@param ... any
---@return any
modalys.get_current_value = function(...) end
---@param ... any
---@return any
modalys.get_energy = function(...) end
---@param ... any
---@return any
modalys.get_info = function(...) end
---@param ... any
---@return integer
modalys.get_inlet_count = function(...) end
---@param ... any
---@return any
modalys.get_mesh = function(...) end
---@param ... any
---@return any
modalys.get_node_coordinates = function(...) end
---@param ... any
---@return string
modalys.get_os = function(...) end
---@param ... any
---@return any
modalys.get_ref = function(...) end
---@param ... any
---@return number
modalys.get_sample_rate = function(...) end
---@param ... any
---@return any
modalys.get_value = function(...) end
---@param ... any
---@return any
modalys.inlet = function(...) end
---@param ... any
---@return any
modalys.post_thru_modalys_tilde = function(...) end
---@param ... any
---@return any
modalys.print = function(...) end
---@param ... any
---@return any
modalys.release = function(...) end
---@param ... any
---@return any
modalys.save_mesh = function(...) end
---@param ... any
---@return any
modalys.set_amplitude_controller = function(...) end
---@param ... any
---@return any
modalys.set_info = function(...) end
---@param ... any
---@return any
modalys.set_value = function(...) end
---@param ... any
---@return any
modalys.transform_mesh = function(...) end
---@param ... any
---@return any
modalys.view = function(...) end
---@param ... any
---@return any
modalys.view_mesh = function(...) end
---@param ... any
---@return any
modalys.inlet_observer = function(...) end
---@param controller any
---@param envelope any
---@return any
modalys.apply_envelope = function(...) end
---@return boolean
modalys.new = function(...) end
---@param sample_rate number
---@return boolean
modalys.set_sample_rate = function(...) end
---@param channels integer
---@return boolean
modalys.set_number_of_channels = function(...) end
---@param seconds number
---@return boolean
modalys.run = function(...) end

---@param ... any
---@return any
function create_controller(...) end
---@param ... any
---@return any
function create_object(...) end
make_object = create_object
---@param ... any
---@return any
function create_access(...) end
make_access = create_access
---@param ... any
---@return any
function create_connection(...) end
make_connection = create_connection
---@param ... any
---@return any
function create_mesh(...) end
make_mesh = create_mesh
---@param ... any
---@return any
function create_input_force_signal_access(...) end
---@param ... any
---@return any
function create_point_input(...) end
---@param ... any
---@return any
function create_point_output(...) end
---@param ... any
---@return any
function create_speed_connection(...) end
---@param ... any
---@return any
function coordinates_to_node(...) end
---@param ... any
---@return any
function extend_mesh(...) end
---@param ... any
---@return any
function freeze_object(...) end
---@param ... any
---@return number
function freq_to_midi(...) end
---@param ... any
---@return number
function midi_to_freq(...) end
---@param ... any
---@return any
function get_current_value(...) end
---@param ... any
---@return any
function get_energy(...) end
---@param ... any
---@return any
function get_info(...) end
---@param ... any
---@return integer
function get_inlet_count(...) end
---@param ... any
---@return any
function get_mesh(...) end
---@param ... any
---@return any
function get_node_coordinates(...) end
---@param ... any
---@return string
function get_os(...) end
---@param ... any
---@return any
function get_ref(...) end
---@param ... any
---@return number
function get_sample_rate(...) end
---@param ... any
---@return any
function get_value(...) end
---@param ... any
---@return any
function inlet(...) end
---@param ... any
---@return any
function post_thru_modalys_tilde(...) end
---@param ... any
---@return any
function release(...) end
---@param ... any
---@return any
function save_mesh(...) end
---@param ... any
---@return any
function set_amplitude_controller(...) end
---@param ... any
---@return any
function set_frequency_controller(...) end
---@param ... any
---@return any
function set_loss_controller(...) end
---@param ... any
---@return any
function set_info(...) end
---@param ... any
---@return any
function set_value(...) end
---@param ... any
---@return any
function set_update_rate(...) end
---@param ... any
---@return any
function transform_mesh(...) end
---@param ... any
---@return any
function view(...) end
---@param ... any
---@return any
function view_mesh(...) end
---@param ... any
---@return any
function dump(...) end
---@param ... any
---@return any
function inlet_observer(...) end
---@param controller any
---@param envelope any
---@return any
function apply_envelope(...) end
---@return boolean
function new(...) end
---@param sample_rate number
---@return boolean
function set_sample_rate(...) end
---@param channels integer
---@return boolean
function set_number_of_channels(...) end
---@param seconds number
---@return boolean
function run(...) end
---@param ... any
---@return any
function ParametricCurve2D(...) end
---@param ... any
---@return any
function ParametricCurve3D(...) end
---@param ... any
---@return any
function ParametricSurface3D(...) end
---@param ... any
---@return any
function Average(...) end
---@param ... any
---@return any
function get_pitched_finite_element_object(...) end

-- mlys.lua lifecycle hooks supplied by Modalys for Max.
---@param ... any
function initialize(...) end
---@param ... any
function update(...) end
