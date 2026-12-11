/*
 * EJERCICIO 4 — Formulario de login con validación
 * Enunciado: Valida que el correo tenga formato válido y que la contraseña
 * tenga al menos 6 caracteres. Muestra errores bajo cada campo.
 * Conceptos: múltiples estados, validación, secureTextEntry, Alert.
 */
import React, { useState } from 'react';
import { View, Text, TextInput, TouchableOpacity, Alert, StyleSheet } from 'react-native';

export default function Ejercicio04() {
  const [correo, setCorreo] = useState('');
  const [clave, setClave] = useState('');
  const [errores, setErrores] = useState({});

  const validar = () => {
    const e = {};
    if (!/^\S+@\S+\.\S+$/.test(correo)) e.correo = 'Correo no válido';
    if (clave.length < 6) e.clave = 'Mínimo 6 caracteres';
    setErrores(e);
    return Object.keys(e).length === 0;
  };

  const enviar = () => {
    if (validar()) Alert.alert('Éxito', `Bienvenido ${correo}`);
  };

  return (
    <View style={styles.contenedor}>
      <TextInput
        style={styles.input}
        placeholder="Correo"
        keyboardType="email-address"
        autoCapitalize="none"
        value={correo}
        onChangeText={setCorreo}
      />
      {errores.correo && <Text style={styles.error}>{errores.correo}</Text>}

      <TextInput
        style={styles.input}
        placeholder="Contraseña"
        secureTextEntry
        value={clave}
        onChangeText={setClave}
      />
      {errores.clave && <Text style={styles.error}>{errores.clave}</Text>}

      <TouchableOpacity style={styles.boton} onPress={enviar}>
        <Text style={styles.botonTexto}>Iniciar sesión</Text>
      </TouchableOpacity>
    </View>
  );
}

const styles = StyleSheet.create({
  contenedor: { flex: 1, justifyContent: 'center', padding: 24 },
  input: { backgroundColor: '#fff', borderRadius: 8, padding: 12, marginTop: 12 },
  error: { color: '#d9534f', marginTop: 4 },
  boton: { backgroundColor: '#0a84ff', padding: 14, borderRadius: 8, marginTop: 20, alignItems: 'center' },
  botonTexto: { color: '#fff', fontWeight: '600', fontSize: 16 },
});
