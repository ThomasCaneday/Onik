import React, { useState } from 'react'
import { View, Text, TextInput, Button } from 'react-native'
import { supabase } from '../lib/supabase'

export default function AuthScreen({ navigation }: any){
  const [email, setEmail] = useState('')
  const [otp, setOtp] = useState('')
  const [stage, setStage] = useState<'email'|'otp'>('email')

  const sendOtp = async () => {
    const { error } = await supabase.auth.signInWithOtp({ email })
    if(!error) setStage('otp')
  }
  const verify = async () => {
    const { data, error } = await supabase.auth.verifyOtp({ email, token: otp, type: 'email' })
    if(!error) navigation.replace('Record')
  }

  return (
    <View style={{ padding: 24 }}>
      {stage==='email' ? (
        <>
          <Text>Enter email</Text>
          <TextInput value={email} onChangeText={setEmail} autoCapitalize='none' style={{ borderWidth:1, padding:8, marginVertical:8 }} />
          <Button title='Send code' onPress={sendOtp} />
        </>
      ) : (
        <>
          <Text>Enter code</Text>
          <TextInput value={otp} onChangeText={setOtp} style={{ borderWidth:1, padding:8, marginVertical:8 }} />
          <Button title='Verify' onPress={verify} />
        </>
      )}
    </View>
  )
}
