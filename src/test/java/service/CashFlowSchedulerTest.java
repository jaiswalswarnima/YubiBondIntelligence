package service;

import model.Bond;
import model.CashFlow;
import org.junit.jupiter.api.Test;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class CashFlowSchedulerTest {

    private final CashFlowScheduler scheduler =
            new CashFlowScheduler();

    @Test
    void shouldGenerateSemiAnnualCashFlows() {
        Bond bond = new Bond(
                "TEST001",
                new BigDecimal("10000"),
                new BigDecimal("0.08"),
                LocalDate.of(2026, 1, 1),
                LocalDate.of(2028, 1, 1),
                2
        );

        List<CashFlow> flows = scheduler.generateCashFlows(bond);

        assertEquals(4, flows.size());
        assertEquals(new BigDecimal("400.00"),
                flows.get(0).getTotalAmount());
        assertEquals(new BigDecimal("10400.00"),
                flows.get(3).getTotalAmount());
    }

    @Test
    void shouldReturnUnmodifiableCashFlows() {
        Bond bond = new Bond(
                "TEST002",
                new BigDecimal("10000"),
                new BigDecimal("0.08"),
                LocalDate.of(2026, 1, 1),
                LocalDate.of(2027, 1, 1),
                2
        );

        List<CashFlow> flows = scheduler.generateCashFlows(bond);

        assertThrows(UnsupportedOperationException.class,
                () -> flows.add(flows.get(0)));
    }
}