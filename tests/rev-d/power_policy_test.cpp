#include "../../firmware/rev-d/power_policy.hpp"

using namespace stackchan::rev_d;

constexpr PowerInputs valid(unsigned soc) {
    return {false, true, soc, true, true, true, true, false, true, true};
}

static_assert(select_power(ChargeCycle::idle, valid(19)).charge_enabled);
static_assert(select_power(ChargeCycle::idle, valid(20)).charge_enabled);
static_assert(!select_power(ChargeCycle::idle, valid(21)).charge_enabled);
static_assert(!select_power(ChargeCycle::unknown, valid(50)).charge_enabled);
static_assert(select_power(ChargeCycle::latched, valid(79)).charge_enabled);
static_assert(!select_power(ChargeCycle::latched, valid(80)).charge_enabled);
static_assert(select_power(ChargeCycle::latched, valid(81)).cycle == ChargeCycle::idle);

constexpr bool safety_and_resume() {
    auto input = valid(50);
    input.servo_high_load = true;
    auto paused = select_power(ChargeCycle::latched, input);
    if (paused.charge_enabled || paused.cycle != ChargeCycle::latched) return false;

    input.servo_high_load = false;
    if (!select_power(paused.cycle, input).charge_enabled) return false;

    input.external_present = false;
    auto unplugged = select_power(paused.cycle, input);
    if (unplugged.charge_enabled || unplugged.servo_supply != ServoSupply::battery) return false;

    input.soc_percent = 20;
    if (select_power(paused.cycle, input).servo_supply != ServoSupply::off) return false;

    input = valid(50);
    input.temperature_ok = false;
    if (select_power(paused.cycle, input).charge_enabled) return false;

    input = valid(50);
    input.charge_margin_verified = false;
    input.external_servo_budget_verified = false;
    input.soc_valid = false;
    auto unknown = select_power(paused.cycle, input);
    if (unknown.charge_enabled || unknown.servo_supply != ServoSupply::off) return false;

    input = valid(50);
    input.fault = true;
    auto fault = select_power(paused.cycle, input);
    return !fault.charge_enabled && fault.servo_supply == ServoSupply::off;
}

static_assert(safety_and_resume());
