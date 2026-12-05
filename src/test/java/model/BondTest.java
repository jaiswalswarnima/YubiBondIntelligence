
package model;

import org.junit.jupiter.api.Test;
import java.math.BigDecimal;
import java.time.LocalDate;

import static org.junit.jupiter.api.Assertions.*;

class BondTest {

    @Test
    void shouldCreateValidBond() {
        Bond bond = new Bond(
            "YUBI001",
            new BigDecimal("10000"),
            new BigDecimal("0.08"),
            LocalDate.of(2026, 1, 1),
            LocalDate.of(2031, 1, 1),
            2
        );

        assertEquals("YUBI001", bond.getBondId());
        assertEquals(new BigDecimal("10000"), bond.getFaceValue());
    }

    @Test
    void shouldRejectNegativeFaceValue() {
        assertThrows(IllegalArgumentException.class, () ->
            new Bond(
                "YUBI001",
                new BigDecimal("-100"),
                new BigDecimal("0.08"),
                LocalDate.of(2026, 1, 1),
                LocalDate.of(2031, 1, 1),
                2
            )
        );
    }

    @Test
    void shouldRejectNegativeCouponRate() {
        assertThrows(IllegalArgumentException.class, () ->
            new Bond(
                "YUBI001",
                new BigDecimal("10000"),
                new BigDecimal("-0.05"),
                LocalDate.of(2026, 1, 1),
                LocalDate.of(2031, 1, 1),
                2
            )
        );
    }

    @Test
    void shouldRejectInvalidMaturityDate() {
        assertThrows(IllegalArgumentException.class, () ->
            new Bond(
                "YUBI001",
                new BigDecimal("10000"),
                new BigDecimal("0.08"),
                LocalDate.of(2031, 1, 1),
                LocalDate.of(2026, 1, 1),
                2
            )
        );
    }
}
