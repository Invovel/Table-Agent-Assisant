#pragma once

namespace stackchan::rev_d {

enum class ChargeCycle { unknown, idle, latched };
enum class ServoSupply { off, external, battery };

struct PowerInputs {
    bool fault;
    bool soc_valid;
    unsigned soc_percent;
    bool temperature_ok;
    bool battery_voltage_ok;
    bool external_present;
    bool charge_margin_verified;
    bool servo_high_load;
    bool external_servo_budget_verified;
    bool battery_servo_capability_verified;
};

struct PowerDecision {
    ChargeCycle cycle;
    bool charge_enabled;
    ServoSupply servo_supply;
};

// The board owner restores the cycle from persistence and verifies the actual
// supply before enabling VM. Each verified budget includes branch limits.
constexpr PowerDecision select_power(ChargeCycle cycle, PowerInputs input) {
    const bool valid_soc = input.soc_valid && input.soc_percent <= 100;
    if (valid_soc && input.soc_percent >= 80) {
        cycle = ChargeCycle::idle;
    } else if (!input.fault && valid_soc && input.temperature_ok &&
               input.battery_voltage_ok && input.soc_percent <= 20) {
        cycle = ChargeCycle::latched;
    }

    const bool battery_safe = !input.fault && valid_soc && input.temperature_ok &&
                              input.battery_voltage_ok;
    const bool charge_enabled = cycle == ChargeCycle::latched && battery_safe &&
                                input.external_present && input.charge_margin_verified &&
                                !input.servo_high_load;

    ServoSupply servo = ServoSupply::off;
    if (!input.fault && input.external_present && input.external_servo_budget_verified) {
        servo = ServoSupply::external;
    } else if (battery_safe && input.soc_percent > 20 && input.battery_servo_capability_verified) {
        servo = ServoSupply::battery;
    }
    return {cycle, charge_enabled, servo};
}

}  // namespace stackchan::rev_d
