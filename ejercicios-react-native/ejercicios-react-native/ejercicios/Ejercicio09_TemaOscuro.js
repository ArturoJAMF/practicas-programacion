/*
 * EJERCICIO 9 — Tema oscuro / claro
 * Enunciado: Alterna entre tema claro y oscuro con un Switch,
 * partiendo del tema del sistema.
 * Conceptos: Switch, useColorScheme, estilos dinámicos.
 */
import React, { useState } from 'react';
import { View, Text, Switch, useColorScheme, StyleSheet } from 'react-native';

const TEMAS = {
  claro: { fondo: '#ffffff', texto: '#111111' },
  oscuro: { fondo: '#121212', texto: '#f1f1f1' },
};

export default function Ejercicio09() {
  const sistema = useColorScheme();
  const [oscuro, setOscuro] = useState(sistema === 'dark');
  const tema = oscuro ? TEMAS.oscuro : TEMAS.claro;

  return (
    <View style={[styles.contenedor, { backgroundColor: tema.fondo }]}>
      <Text style={[styles.texto, { color: tema.texto }]}>
        Modo {oscuro ? 'oscuro 🌙' : 'claro ☀️'}
      </Text>
      <Switch value={oscuro} onValueChange={setOscuro} />
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, justifyContent: 'center', alignItems: 'center', gap: 16 },
  texto: { fontSize: 24, fontWeight: '600' },
});
