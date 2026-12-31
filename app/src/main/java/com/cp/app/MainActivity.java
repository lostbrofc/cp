package com.cp.app;

import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
import android.widget.LinearLayout;
import android.view.Gravity;

public class MainActivity extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        LinearLayout layout = new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        layout.setGravity(Gravity.CENTER);

        TextView titulo = new TextView(this);
        titulo.setText("CP - Controle Pessoal");
        titulo.setTextSize(25);

        TextView status = new TextView(this);
        status.setText("Aplicativo instalado e pronto.");
        status.setTextSize(17);

        layout.addView(titulo);
        layout.addView(status);

        setContentView(layout);
    }
}
