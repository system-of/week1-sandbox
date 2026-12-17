module gate_tb;
    reg a, b;
    wire y_and, y_xor;

    assign y_and = a & b;
    assign y_xor = a ^ b;

    initial begin
        $dumpfile("gate.vcd");
        $dumpvars(0, gate_tb);
        a = 0; b = 0; #10;
        a = 0; b = 1; #10;
        a = 1; b = 0; #10;
        a = 1; b = 1; #10;
        $finish;
    end
endmodule