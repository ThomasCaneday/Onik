import React, { useEffect, useState } from 'react'
import { View, Text, ScrollView, RefreshControl, Button } from 'react-native'

const API = process.env.EXPO_PUBLIC_API_URL!

export default function MeetingScreen({ route }: any){
  const { id } = route.params
  const [data, setData] = useState<any>(null)
  const [refreshing, setRefreshing] = useState(false)

  const load = async () => {
    const r = await fetch(`${API}/v1/meetings/${id}`)
    const j = await r.json()
    setData(j)
  }
  useEffect(()=>{ load() },[])

  return (
    <ScrollView style={{ padding: 24 }} refreshControl={<RefreshControl refreshing={refreshing} onRefresh={async()=>{ setRefreshing(true); await load(); setRefreshing(false) }} />}>
      <Text style={{ fontWeight:'700', fontSize:18 }}>{data?.title || 'Meeting'}</Text>
      <Text>Status: {data?.status}</Text>
      <Text style={{ marginTop:12, fontWeight:'700' }}>Summary</Text>
      <Text>{data?.notes?.summary || '—'}</Text>
      <Text style={{ marginTop:12, fontWeight:'700' }}>Next steps</Text>
      <Text>{data?.notes?.next_steps || '—'}</Text>
      <Text style={{ marginTop:12, fontWeight:'700' }}>Action items</Text>
      <Text>{data?.notes?.action_items || '—'}</Text>
      <Button title='Sync to HubSpot' onPress={async()=>{
        await fetch(`${API}/v1/crm/${id}/hubspot-note`, { method:'POST' })
        await load()
      }} />
    </ScrollView>
  )
}
